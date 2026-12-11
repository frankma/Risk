"""Tests for the reader build, run on the repo's chapters as they stand."""
import re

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


def test_every_internal_link_lands_on_an_element_id(page):
    # The PDF runs no script, so a link must point at an id that exists, not at a view the script resolves.
    ids = set(re.findall(r' id="([^"]+)"', page))
    for target in set(re.findall(r'href="#([^"]*)"', page)):
        assert target in ids, target


def test_a_link_to_a_chapter_lands_on_its_title(page):
    for vid, *_ in build_reader.CHAPTERS:
        assert f'<h1 id="{vid}">' in page
    assert '<h1 id="overview">' in page


def test_the_print_drops_the_link_to_the_repository(page):
    assert '<p class="source">Built from the Markdown chapters in the public <a href="https://github.com' in page
    assert ".page-foot .source { display: none; }" in page
    # Outside the source note, nothing in a printed view or the footer points to the repository.
    printed = page.split("<main>", 1)[1].replace(re.search(r'<p class="source">.*?</p>', page, re.S).group(0), "")
    assert "github" not in printed.lower()
