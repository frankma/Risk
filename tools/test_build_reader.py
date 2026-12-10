"""Tests for the reader build, run on the repo's chapters as they stand."""
import pytest

import build_reader


@pytest.fixture(scope="module")
def page(tmp_path_factory):
    return build_reader.build(tmp_path_factory.mktemp("reader") / "index.html")


def test_the_page_is_a_complete_document(page):
    assert page.startswith("<!doctype html>")
    assert page.endswith("</html>\n")
    assert "<title>Risk</title>" in page


def test_every_chapter_has_a_view(page):
    for vid, *_ in build_reader.CHAPTERS:
        assert f'id="view-{vid}"' in page
    assert 'id="view-overview"' in page


def test_every_chapter_file_is_in_the_reader():
    files = {f"{d.name}/{f.name}" for d in (build_reader.REPO / "framework", build_reader.REPO / "pillars")
             for f in d.glob("*.md")}
    assert files == set(build_reader.FILE_TO_VIEW)


def test_a_link_to_an_unknown_file_stops_the_build():
    with pytest.raises(SystemExit, match="Unmapped link"):
        build_reader.rewrite_links('<a href="missing.md">x</a>', "framework/00-philosophy.md")


def test_links_to_chapters_become_view_anchors():
    body = build_reader.rewrite_links('<a href="05-principles.md#4-exceptions">x</a>', "framework/00-philosophy.md")
    assert body == '<a href="#principles--4-exceptions">x</a>'


def test_the_reader_links_the_film_and_embeds_none(page):
    assert '<a class="rail-film" href="film/">' in page
    assert "<iframe" not in page


def test_chapter_text_is_set_as_plain_paragraphs(page):
    # Only the overview masthead carries a lede; a chapter's essentials read as ordinary text.
    assert page.count('class="lede"') == 1


def test_the_overview_says_who_the_framework_is_for(page):
    assert "not an implementation manual or a standard" in page


def test_the_reader_prints_every_view_on_a4_pages(page):
    assert "@page { size: A4;" in page
    assert ".view, .view[hidden] { display: block !important; }" in page
    assert ".view + .view { break-before: page; }" in page
    assert "body::before, .rail, .pager { display: none !important; }" in page


def test_the_reader_links_the_pdf(page):
    assert '<a class="rail-film" href="risk.pdf" download>Download the PDF</a>' in page


def test_the_print_leaves_out_the_concept_map_and_every_sources_section(page):
    assert "#overview--concept-map, #overview--concept-map ~ *, h2.sources, h2.sources ~ * { display: none" in page
    for vid, *_ in build_reader.CHAPTERS:
        assert f'<h2 id="{vid}--sources" class="sources">' in page


def test_the_rail_still_lists_every_sources_section(page):
    for vid, *_ in build_reader.CHAPTERS:
        assert f'<a href="#{vid}--sources">Sources</a>' in page
