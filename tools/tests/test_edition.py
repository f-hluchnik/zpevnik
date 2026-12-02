"""Unit tests for the book facts and the edition files.

Run from the repository root: python3 -m unittest discover -s tools
"""
import tempfile
import unittest
from pathlib import Path

from edition import (BlockSettings, Book, CoverSettings, EditionError, PrintSettings, printed_editions, read_book,
                     read_edition, read_print_settings)
from paths import BOOK_FILE
from .songs_builder import make_song

BOOK_TOML = '''title = "Kniha"
author = "Autor"
start_year = 2019
source = "https://example.org/kniha"
base_edition = "full"
'''
FULL_TOML = '''all = true
cover_image = "../../images/cover.jpg"
before_songs = []
after_contents = []
[pages]
cover = "shared"
halftitle = "shared"
titlepage = "shared"
'''
BOOK = Book("Kniha", "Autor", 2019, "https://example.org/kniha", "full")
SONGS = [make_song("alfa", "Alfa", artists=("kryl",)), make_song("beta", "Beta"),
         make_song("gama", "Gama", collections=("filmy",))]
SLUGS = {"kryl", "filmy", "abba"}
PAGES_SHARED = '[pages]\ncover = "shared"\nhalftitle = "shared"\ntitlepage = "shared"\n'


class Repository:
    """A temporary checkout with the book file, the full edition and a cover image."""

    def __init__(self, tmp: str):
        self.root = Path(tmp)
        self.write(str(BOOK_FILE), BOOK_TOML)
        self.write("editions/full/edition.toml", FULL_TOML)
        self.write("images/cover.jpg", "")

    def write(self, path: str, text: str) -> None:
        (self.root / path).parent.mkdir(parents=True, exist_ok=True)
        (self.root / path).write_text(text, encoding="utf-8")

    def edition(self, toml: str, name: str = "lite", **files: str):
        """Write editions/<name>/edition.toml and the given files of its folder, then read it."""
        self.write(f"editions/{name}/edition.toml", toml)
        for file, text in files.items():
            self.write(f"editions/{name}/{file}", text)
        return read_edition(self.root, name, BOOK, SONGS, SLUGS)


def lite(selection: str = 'songs = ["alfa"]', extra: str = "", pages: str = PAGES_SHARED,
         cover_image: str = 'cover_image = "../../images/cover.jpg"\n') -> str:
    """An edition file: the selection, extra keys, a cover image and the pages."""
    return f"{selection}\n{extra}{cover_image}before_songs = []\nafter_contents = []\n{pages}"


class ReadBook(unittest.TestCase):
    def test_the_book_file_is_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(read_book(Repository(tmp).root), BOOK)

    def test_missing_unknown_and_wrong_keys_are_reported_together(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Repository(tmp)
            repo.write(str(BOOK_FILE), BOOK_TOML.replace("2019", '"2019"').replace('author = "Autor"\n', "")
                       + 'place = "Brno"\n')
            with self.assertRaises(EditionError) as caught:
                read_book(repo.root)
        self.assertEqual(caught.exception.errors, ["missing key 'author'", "unknown key 'place'",
                                                   "'start_year' must be an integer"])

    def test_the_base_edition_must_exist(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Repository(tmp)
            repo.write(str(BOOK_FILE), BOOK_TOML.replace('"full"', '"none"'))
            with self.assertRaises(EditionError) as caught:
                read_book(repo.root)
        self.assertIn("base_edition 'none'", caught.exception.errors[0])


class ReadEdition(unittest.TestCase):
    def read(self, toml: str, name: str = "lite", **files: str):
        with tempfile.TemporaryDirectory() as tmp:
            return Repository(tmp).edition(toml, name, **files)

    def errors(self, toml: str, name: str = "lite", **files: str) -> list[str]:
        with self.assertRaises(EditionError) as caught:
            self.read(toml, name, **files)
        return caught.exception.errors

    def test_the_full_book_takes_every_song_and_the_shared_pages(self):
        with tempfile.TemporaryDirectory() as tmp:
            edition = read_edition(Repository(tmp).root, "full", BOOK, SONGS, SLUGS)
        self.assertEqual(edition.select(SONGS), SONGS)
        self.assertEqual(edition.pages, {"cover": "shared-pages/cover", "halftitle": "shared-pages/halftitle",
                                         "titlepage": "shared-pages/titlepage"})
        self.assertEqual(edition.cover_image, "images/cover.jpg")
        self.assertEqual((edition.title, edition.subtitle, edition.editors), ("Kniha", None, ()))

    def test_songs_by_id_and_by_artist_or_collection(self):
        edition = self.read(lite('songs = ["beta"]\nartists = ["filmy"]'))
        self.assertEqual([song.id for song in edition.select(SONGS)], ["beta", "gama"])

    def test_own_pages_and_listed_files_resolve_to_tex_paths(self):
        toml = lite(extra='title = "Lite"\nsubtitle = "výběr"\neditors = ["A", "B"]\nimprint = "credits.tex"\n',
                    pages='[pages]\ncover = "own"\nhalftitle = "shared"\ntitlepage = "own"\n', cover_image="")
        toml = toml.replace("before_songs = []", 'before_songs = ["intro.tex", "../full/foreword.tex"]')
        with tempfile.TemporaryDirectory() as tmp:
            repo = Repository(tmp)
            repo.write("editions/full/foreword.tex", "")
            edition = repo.edition(toml, **{"cover.tex": "", "titlepage.tex": "", "credits.tex": "", "intro.tex": ""})
        self.assertEqual(edition.pages["cover"], "editions/lite/cover")
        self.assertEqual(edition.pages["titlepage"], "editions/lite/titlepage")
        self.assertEqual(edition.imprint, "editions/lite/credits")
        self.assertEqual(edition.before_songs, ("editions/lite/intro", "editions/full/foreword"))
        self.assertEqual((edition.title, edition.subtitle, edition.editors), ("Lite", "výběr", ("A", "B")))
        self.assertIsNone(edition.cover_image)

    def test_a_bad_edition_name_is_an_error(self):
        self.assertIn("must match", self.errors(lite(), name="Lite Edition")[0])

    def test_a_missing_edition_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(EditionError) as caught:
                read_edition(Repository(tmp).root, "none", BOOK, SONGS, SLUGS)
        self.assertEqual(caught.exception.errors, ["no such file"])

    def test_missing_unknown_and_wrong_keys(self):
        toml = 'songs = "alfa"\nfile = "x"\n'
        self.assertEqual(self.errors(toml), ["missing key 'pages'", "unknown key 'file'",
                                             "'songs' must be a list of non-empty strings"])

    def test_before_songs_and_after_contents_may_be_left_out(self):
        edition = self.read(lite().replace("before_songs = []\nafter_contents = []\n", ""))
        self.assertEqual((edition.before_songs, edition.after_contents), ((), ()))

    def test_every_page_must_be_declared_shared_or_own(self):
        pages = '[pages]\ncover = "shared"\nhalftitle = "mine"\nback = "own"\n'
        self.assertEqual(self.errors(lite(pages=pages)), ["pages: missing key 'titlepage'",
                                                          "pages: unknown key 'back'",
                                                          "pages: 'halftitle' must be \"shared\" or \"own\""])

    def test_all_must_be_true(self):
        self.assertEqual(self.errors(lite("all = false")), ["'all' must be true"])

    def test_all_goes_without_a_selection(self):
        self.assertIn("'all' goes without 'songs' and 'artists'", self.errors(lite('all = true\nsongs = ["alfa"]')))

    def test_a_selection_is_required(self):
        self.assertIn("no selection", self.errors(lite(""))[0])

    def test_unknown_song_ids_and_slugs(self):
        self.assertEqual(self.errors(lite('songs = ["alfa", "nic"]\nartists = ["nikdo"]')),
                         ["'songs': unknown song id 'nic'", "'artists': unknown registry slug 'nikdo'"])

    def test_a_selection_without_songs(self):
        self.assertEqual(self.errors(lite('artists = ["abba"]')), ["the selection has no songs"])

    def test_a_shared_cover_needs_an_existing_image(self):
        self.assertEqual(self.errors(lite(cover_image="")), ["a shared cover needs 'cover_image'"])
        self.assertEqual(self.errors(lite(cover_image='cover_image = "nic.jpg"\n')),
                         ["'cover_image': nic.jpg is not a file of the repository"])

    def test_an_own_cover_takes_no_cover_image(self):
        pages = '[pages]\ncover = "own"\nhalftitle = "shared"\ntitlepage = "shared"\n'
        self.assertEqual(self.errors(lite(pages=pages), **{"cover.tex": ""}),
                         ["'cover_image' goes with a shared cover only"])

    def test_an_own_page_must_exist(self):
        pages = '[pages]\ncover = "shared"\nhalftitle = "own"\ntitlepage = "shared"\n'
        self.assertEqual(self.errors(lite(pages=pages)), ["'pages.halftitle': halftitle.tex does not exist"])

    def test_a_listed_file_must_exist(self):
        self.assertEqual(self.errors(lite(extra='imprint = "credits.tex"\n')),
                         ["'imprint': credits.tex does not exist"])

    def test_a_listed_file_must_be_a_tex_file_directly_in_an_edition_folder(self):
        for reference in ("notes.txt", "../../shared-pages/cover.tex", "sub/page.tex"):
            with self.subTest(reference=reference):
                errors = self.errors(lite().replace("before_songs = []", f'before_songs = ["{reference}"]'))
                self.assertEqual(errors, [f"'before_songs': {reference} must be a .tex file in an edition folder"])

    def test_an_unreferenced_tex_file_in_the_folder_is_an_error(self):
        self.assertEqual(self.errors(lite(), **{"titulnilist.tex": ""}),
                         ["titulnilist.tex is not referenced by edition.toml"])


PRINT_TABLE = """[print.block]
paper = "A5"
ink = "black"
cover = false
crop_marks = true
spine_margin_mm = 12.5
outer_margin_mm = 4
footnote_size_pt = 9.5
"""
PRINTED_BLOCK = BlockSettings(paper="A5", ink="black", cover=False, crop_marks=True, spine_margin_mm=12.5,
                              outer_margin_mm=4, footnote_size_pt=9.5)


class PrintSettingsCase(unittest.TestCase):
    """Reads the [print] table of an edition in a temporary checkout with a profile and a design."""

    def settings(self, toml: str) -> PrintSettings:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Repository(tmp)
            repo.write("editions/lite/edition.toml", toml)
            repo.write("editions/lite/printer.icc", "a profile")
            repo.write("editions/lite/cover/design.tex", "% a design")
            return read_print_settings(repo.root, "lite")

    def errors(self, toml: str) -> list[str]:
        """The errors of the table, the same from the print step and from the generator."""
        with tempfile.TemporaryDirectory() as tmp:
            repo = Repository(tmp)
            repo.write("editions/lite/printer.icc", "a profile")
            repo.write("editions/lite/cover/design.tex", "% a design")
            with self.assertRaises(EditionError) as from_print:
                repo.write("editions/lite/edition.toml", toml)
                read_print_settings(repo.root, "lite")
            with self.assertRaises(EditionError) as from_edition:
                repo.edition(toml)
        self.assertEqual(from_print.exception.errors, from_edition.exception.errors)
        return from_print.exception.errors


class PrintTable(PrintSettingsCase):
    """The [print] table and its [print.block]: what the printer of an edition gets."""

    def test_the_table_is_read(self):
        self.assertEqual(self.settings(lite() + PRINT_TABLE), PrintSettings(block=PRINTED_BLOCK))

    def test_the_edition_carries_the_table_for_the_generator(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(Repository(tmp).edition(lite() + PRINT_TABLE).printing.block, PRINTED_BLOCK)

    def test_without_the_table_the_block_is_the_screen_book_on_a4(self):
        self.assertEqual(self.settings(lite()), PrintSettings(block=BlockSettings(
            paper="A4", ink="colour", colour="rgb", profile="FOGRA39", cover=True, crop_marks=False,
            bleed_mm=0, spine_margin_mm=0, outer_margin_mm=0, footnote_size_pt=None)))

    def test_a_cmyk_block_names_its_profile_by_its_path_from_the_root(self):
        table = '[print.block]\ncolour = "cmyk"\nprofile = "printer.icc"\n'
        self.assertEqual(self.settings(lite() + table).block.profile, "editions/lite/printer.icc")

    def test_every_key_is_checked(self):
        table = ('[print]\nsheet = 1\n[print.block]\npaper = "A3"\nink = "red"\ncolour = "lab"\n'
                 'cover = "no"\nbleed_mm = -1\nfootnote_size_pt = 0\nmargin = 2\n')
        self.assertEqual(self.errors(lite() + table), [
            "print: unknown key 'sheet'",
            "print.block: unknown key 'margin'",
            'print.block: \'paper\' must be "A4" or "A5"',
            'print.block: \'colour\' must be "rgb" or "cmyk"',
            "print.block: 'bleed_mm' must be a number of millimetres, 0 or more",
            'print.block: \'ink\' must be "colour" or "black"',
            "print.block: 'cover' must be true or false",
            "print.block: 'footnote_size_pt' must be a type size in points, more than 0"])

    def test_the_keys_must_go_together(self):
        table = ('[print.block]\nink = "black"\ncolour = "rgb"\nprofile = "printer.icc"\n'
                 'crop_marks = true\nbleed_mm = 16\n')
        self.assertEqual(self.errors(lite() + table), [
            "print.block: 'colour' goes with ink = \"colour\": black ink is black ink only",
            "print.block: 'profile' goes with colour = \"cmyk\"",
            "print.block: a bleed_mm of 16 does not fit the 15.0 mm around the page for the crop marks"])

    def test_a_profile_is_a_file_of_the_repository(self):
        table = '[print.block]\ncolour = "cmyk"\nprofile = "missing.icc"\n'
        self.assertEqual(self.errors(lite() + table), [
            "print.block: 'profile' must be FOGRA39 or a .icc file of the repository, not missing.icc"])

    def test_print_and_its_block_must_be_tables(self):
        with self.assertRaises(EditionError) as caught:
            self.settings('print = "yes"\n' + lite())
        self.assertEqual(caught.exception.errors, ["'print' must be a table"])
        self.assertEqual(self.errors(lite() + "[print]\nblock = 1\n"), ["print: 'block' must be a table"])


    def test_the_editions_that_go_to_a_printer_are_those_with_the_table(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Repository(tmp)
            repo.write("editions/lite/edition.toml", lite() + PRINT_TABLE)
            repo.write("editions/plain/edition.toml", lite())
            repo.write("editions/sheet/edition.toml", lite() + "[print]\n")
            self.assertEqual(printed_editions(repo.root), ["lite", "sheet"])


COVER_TABLE = '[print.cover]\ndesign = "cover/design.tex"\npaper = "A5"\ncolour = "cmyk"\nbleed_mm = 3\n'


class CoverTable(PrintSettingsCase):
    """The [print.cover] table: a cover printed separately, from the edition's design."""

    def test_the_table_is_read_with_the_design_from_the_root(self):
        self.assertEqual(self.settings(lite() + COVER_TABLE).cover, CoverSettings(
            design="editions/lite/cover/design.tex", paper="A5", colour="cmyk", bleed_mm=3))

    def test_without_the_table_there_is_no_separate_cover(self):
        self.assertIsNone(self.settings(lite()).cover)

    def test_a_separate_cover_leaves_the_books_own_out_of_the_block_unless_the_block_says(self):
        self.assertFalse(self.settings(lite() + COVER_TABLE).block.cover)
        self.assertTrue(self.settings(lite() + "[print.block]\ncover = true\n" + COVER_TABLE).block.cover)

    def test_the_design_is_required_and_the_cover_has_no_block_keys(self):
        self.assertEqual(self.errors(lite() + '[print.cover]\nink = "black"\n'), [
            "print.cover: missing key 'design'", "print.cover: unknown key 'ink'"])

    def test_the_page_keys_are_checked_as_for_the_block(self):
        table = '[print.cover]\ndesign = "cover/design.tex"\nprofile = "printer.icc"\n'
        self.assertEqual(self.errors(lite() + table), ["print.cover: 'profile' goes with colour = \"cmyk\""])

    def test_the_design_is_a_tex_file_of_the_edition(self):
        for design in ("cover/missing.tex", "../full/cover/design.tex", "printer.icc"):
            with self.subTest(design):
                self.assertEqual(self.errors(lite() + f'[print.cover]\ndesign = "{design}"\n'), [
                    f"print.cover: 'design' must be a .tex file in the edition's folder, not {design}"])

