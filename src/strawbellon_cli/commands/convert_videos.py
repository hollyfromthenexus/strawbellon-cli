import shutil
from collections.abc import Iterator
from glob import iglob
from os import path
from pathlib import Path

import click

from strawbellon_cli.echo import (
    echo,
    echo_error,
    echo_stepline,
    echo_success,
    echo_warning,
)
from strawbellon_cli.styling import style_text_highlight
from strawbellon_cli.video_utils import convert_video_to_archival, video_file_extensions


@click.command()
@click.argument(
    "source-directory",
    type=click.Path(file_okay=False, dir_okay=True, exists=True, path_type=Path),
)
@click.argument(
    "destination-directory",
    type=click.Path(file_okay=False, dir_okay=True, path_type=Path),
)
def convert_videos(
    source_directory: Path,
    destination_directory: Path,
) -> None:
    """
    Recursively convert all files within some directory, and write them out to a
    destination directory (while matching the folder structure).

    source-directory: The path to the directory containing video files underneath
    it. This directory will be scanned recursively.

    destination-directory: The path to the directory which will hold the converted
    videos. If this path / required subpaths don't exist, this command will create
    them as needed.
    """

    # Locate all video paths, recursively, under the source directory.
    echo(f"Locating videos in '{style_text_highlight(source_directory)}'...")
    video_src_paths = list(_find_videos(source_directory))
    echo_stepline(f"Located {len(video_src_paths)} videos.")

    temp_destination = destination_directory / ".tmp-strawbellon"
    temp_destination.mkdir(exist_ok=True, parents=True)
    echo_stepline(f"Created temp dir '{temp_destination}'.")

    # Encode each video, and make sure the destination structure matches the source structure.
    for video_src in video_src_paths:
        echo()
        echo(f"Encoding '{style_text_highlight(video_src)}'...")

        # Setup paths so that the destination path matches the structure of the source.
        source_full_path = source_directory / video_src
        destination_parent_path = destination_directory / video_src.parent
        (filename, _) = path.splitext(video_src.name)
        new_filename = filename + ".mkv"

        destination_full_path = destination_parent_path / new_filename
        temp_destination_full_path = temp_destination / new_filename

        # If there's already a video at the final path, skip this video.
        if destination_full_path.exists():
            echo_warning("Video already exists, skipping...")
            continue

        # If there's already a partially converted video, remove it so the new encode doesn't freeze.
        if temp_destination_full_path.exists():
            temp_destination_full_path.unlink(missing_ok=True)
            echo_warning("Partial encode found, removing and re-trying...")

        # Encode the video to a temporary path.
        try:
            convert_video_to_archival(source_full_path, temp_destination_full_path)
            echo_stepline(f"Encoded to '{temp_destination_full_path}'.")
        except Exception as e:  # noqa: BLE001
            echo_error(e)
            echo_error("Failed to encode video, skipping...")
            continue

        # Move the encoded video to the final path.
        destination_parent_path.mkdir(exist_ok=True, parents=True)
        temp_destination_full_path.move(destination_full_path)
        echo_stepline(f"Moved to '{destination_full_path}'.")

    # Clean up the temp directory
    shutil.rmtree(temp_destination)
    echo_stepline(f"Cleaned temp dir '{temp_destination}'.")

    echo_success(
        f"Finished encoding {len(video_src_paths)} out to '{destination_directory}'."
    )


def _find_videos(root_dir: Path) -> Iterator[Path]:

    for extension in video_file_extensions:
        for filename in iglob(
            f"**/*.{extension}", root_dir=root_dir, include_hidden=True, recursive=True
        ):
            yield Path(filename)
