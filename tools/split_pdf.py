"""Split, join and verify two PDF parts with PyMuPDF."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

import fitz


def sha256(path: Path) -> str:
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def describe(path: Path) -> None:
    with fitz.open(path) as doc:
        print(f'{path}: {path.stat().st_size} bytes, {len(doc)} pages, '
              f'{len(doc.get_toc())} bookmarks, sha256={sha256(path)}')


def outline_for_range(toc: list, start: int, end: int) -> list:
    """Keep in-range headings and ancestors needed for their hierarchy."""
    selected = {}
    ancestors = []
    for index, (level, title, page) in enumerate(toc):
        ancestors = ancestors[:level - 1]
        if start <= page <= end:
            for ancestor_index in ancestors:
                depth, heading, target = toc[ancestor_index]
                selected[ancestor_index] = [depth, heading, max(1, target - start + 1)]
            selected[index] = [level, title, page - start + 1]
        ancestors.append(index)
    return [selected[index] for index in sorted(selected)]


def split(source: Path, cut: int, directory: Path) -> None:
    with fitz.open(source) as original:
        if not 0 < cut < len(original):
            raise ValueError('Cut must be between 1 and page_count - 1.')
        directory.mkdir(parents=True, exist_ok=True)
        outputs = [directory / f'{source.stem}.part{i}of2.pdf' for i in (1, 2)]
        if any(path.exists() for path in outputs):
            raise FileExistsError('Output PDF already exists; choose an empty output directory.')
        toc = original.get_toc()
        for path, start, end in zip(outputs, (1, cut + 1), (cut, len(original))):
            with fitz.open() as part:
                part.insert_pdf(original, from_page=start - 1, to_page=end - 1)
                part.set_metadata(original.metadata)
                part.set_toc(outline_for_range(toc, start, end))
                part.save(path, garbage=4, deflate=True)
            describe(path)
    if any(path.stat().st_size >= 95_000_000 for path in outputs):
        raise ValueError('A part is >= 95 MB; choose another cut in a new output directory.')


def join(first: Path, second: Path, output: Path) -> None:
    if output.exists():
        raise FileExistsError(f'Output already exists: {output}')
    with fitz.open(first) as a, fitz.open(second) as b, fitz.open() as merged:
        merged.insert_pdf(a)
        merged.insert_pdf(b)
        merged.set_metadata(a.metadata)
        toc = a.get_toc()
        continuation = b.get_toc()
        # Remove repeated ancestor bookmarks inserted at the split boundary.
        ancestors = []
        for level, title, page in toc:
            ancestors = ancestors[:level - 1] + [(level, title)]
        skip = 0
        for entry, ancestor in zip(continuation, ancestors):
            if entry[2] != 1 or tuple(entry[:2]) != ancestor:
                break
            skip += 1
        toc.extend([level, title, page + len(a) if page > 0 else page]
                   for level, title, page in continuation[skip:])
        merged.set_toc(toc)
        merged.save(output, garbage=4, deflate=True)
    describe(output)


def verify(source: Path, first: Path, second: Path, samples: int = 64) -> None:
    if samples < 50:
        raise ValueError('Use at least 50 samples.')
    with fitz.open(source) as original, fitz.open(first) as a, fitz.open(second) as b:
        total, cut = len(original), len(a)
        if cut + len(b) != total:
            raise ValueError(f'Page count mismatch: {cut} + {len(b)} != {total}')
        count = min(samples, total)
        indices = {round(i * (total - 1) / max(1, count - 1)) for i in range(count)}
        indices.update((cut - 1, cut))
        mismatches = []
        for index in sorted(indices):
            part, local = (a, index) if index < cut else (b, index - cut)
            if original[index].get_text() != part[local].get_text():
                mismatches.append(index + 1)
        if mismatches:
            raise ValueError(f'Text mismatch on original pages: {mismatches}')
        # Compare rendered pixels at both ends and around the boundary.
        render_indices = {0, cut - 1, cut, total - 1}
        for index in sorted(render_indices):
            part, local = (a, index) if index < cut else (b, index - cut)
            before = original[index].get_pixmap()
            after = part[local].get_pixmap()
            if (before.width, before.height, before.samples) != (after.width, after.height, after.samples):
                raise ValueError(f'Render mismatch on original page {index + 1}')
        print(f'PASS: {cut} + {len(b)} = {total} pages; '
              f'{len(indices)}/{len(indices)} sampled pages match text exactly; '
              f'{len(render_indices)}/{len(render_indices)} rendered pages match pixels.')


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    split_parser = commands.add_parser('split')
    split_parser.add_argument('source', type=Path)
    split_parser.add_argument('cut', type=int, help='Last original page of part 1 (1-based)')
    split_parser.add_argument('directory', type=Path)
    join_parser = commands.add_parser('join')
    join_parser.add_argument('first', type=Path)
    join_parser.add_argument('second', type=Path)
    join_parser.add_argument('output', type=Path)
    verify_parser = commands.add_parser('verify')
    verify_parser.add_argument('source', type=Path)
    verify_parser.add_argument('first', type=Path)
    verify_parser.add_argument('second', type=Path)
    verify_parser.add_argument('--samples', type=int, default=64)
    args = parser.parse_args()
    if args.command == 'split':
        split(args.source, args.cut, args.directory)
    elif args.command == 'join':
        join(args.first, args.second, args.output)
    else:
        verify(args.source, args.first, args.second, args.samples)


if __name__ == '__main__':
    main()
