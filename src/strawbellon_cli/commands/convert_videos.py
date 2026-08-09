from collections.abc import Iterator
from glob import iglob
from os import path
from pathlib import Path

import click

from strawbellon_cli.echo import echo, echo_stepline, echo_success
from strawbellon_cli.styling import style_text_highlight
from strawbellon_cli.video_utils import convert_video, video_file_extensions

default_preset_path = path.join(
    path.dirname(__file__), "..", "handbrake-presets", "AV1-ARCHIVE.json"
)
default_preset_name = "AV1-ARCHIVE"


@click.command()
@click.argument(
    "source-directory",
    type=click.Path(file_okay=False, dir_okay=True, exists=True, path_type=Path),
)
@click.argument(
    "destination-directory",
    type=click.Path(file_okay=False, dir_okay=True, path_type=Path),
)
@click.argument(
    "preset-path",
    type=click.Path(file_okay=True, dir_okay=False, exists=True, path_type=Path),
    default=Path(default_preset_path),
)
@click.argument("preset-name", default=default_preset_name)
def convert_videos(
    source_directory: Path,
    destination_directory: Path,
    preset_path: Path,
    preset_name: str,
) -> None:
    """
    Recursively convert all files within some directory, and write them out to a
    destination directory (while matching the folder structure).

    source-directory: The path to the directory containing video files underneath
    it. This directory will be scanned recursively.

    destination-directory: The path to the directory which will hold the converted
    videos. If this path / required subpaths don't exist, this command will create
    them as needed.

    preset-path: The path to the handbrake preset json to load, which holds the
    preset that should be used when encoding the videos. Defaults to the
    AV1-ARCHIVE.json preset included with strawbellon.

    preset-name: The name of the handbrake preset to use when encoding the videos.
    Defaults to AV1-ARCHIVE.
    """

    # Locate all video paths, recursively, under the source directory.
    echo(f"Locating videos in '{style_text_highlight(source_directory)}'...")
    video_src_paths = list(_find_videos(source_directory))
    echo_stepline(f"Located {len(video_src_paths)} videos.")

    # Encode each video, and make sure the destination structure matches the source structure.
    for video_src in video_src_paths:
        echo()
        echo(f"Encoding '{style_text_highlight(video_src)}'...")

        # Setup paths so that the destination path matches the structure of the source.
        source_full_path = source_directory / video_src
        destination_parent_path = destination_directory / video_src.parent
        destination_full_path = destination_parent_path / video_src.name

        # Ensure that the destination path exists
        destination_parent_path.mkdir(exist_ok=True)

        # ...and encode the video!
        convert_video(
            source_full_path,
            destination_full_path,
            preset_path,
            preset_name,
        )
        echo_stepline(f"Encoded to '{destination_full_path}'.")

    echo_success(
        f"Finished encoding {len(video_src_paths)} out to '{destination_directory}'."
    )


def _find_videos(root_dir: Path) -> Iterator[Path]:

    for extension in video_file_extensions:
        for filename in iglob(
            f"**/*.{extension}", root_dir=root_dir, include_hidden=True, recursive=True
        ):
            yield Path(filename)
