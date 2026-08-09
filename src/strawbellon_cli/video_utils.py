from pathlib import Path

from handbrake import HandBrake
from handbrake.models.progress import Progress
from tqdm import tqdm

from strawbellon_cli.styling import progress_bar_fmt

video_file_extensions = [
    "3g2",
    "3gp",
    "a64",
    "apng",
    "asf",
    "avi",
    "avm2",
    "avs2",
    "caf",
    "cavsvideo",
    "cpk",
    "dash",
    "dirac",
    "dnxhd",
    "dv",
    "dvd",
    "f4v",
    "film_cpk",
    "filmstrip",
    "fits",
    "flv",
    "gif",
    "gxf",
    "h261",
    "h263",
    "h264",
    "hds",
    "hevc",
    "hls",
    "ico",
    "ipod",
    "ismv",
    "ivf",
    "m4v",
    "matroska",
    "mkv",
    "mov",
    "mp4",
    "mpeg",
    "mpeg1video",
    "mpeg2video",
    "mpegts",
    "mts",
    "mjpeg",
    "mxf",
    "mxf_d10",
    "mxf_opatom",
    "nut",
    "oga",
    "ogv",
    "opus",
    "psp",
    "rm",
    "roq",
    "rtp",
    "rtp_mpegts",
    "rtsp",
    "sap",
    "scc",
    "segment",
    "smjpeg",
    "smoothstreaming",
    "spx",
    "svcd",
    "swf",
    "tee",
    "vcd",
    "vc1",
    "vc1test",
    "vob",
    "wav",
    "webm",
    "webm_chunk",
    "webm_dash_manifest",
    "webp",
    "webvtt",
    "wtv",
    "wv",
    "yuv4mpegpipe",
]


def convert_video(
    video_source: Path, video_destination: Path, preset_path: Path, preset_name: str
) -> None:
    h = HandBrake()

    with tqdm(total=100, bar_format=progress_bar_fmt) as progress_bar:
        last_progress = 0

        def update_progress(p: Progress) -> None:
            nonlocal last_progress
            progress_bar.update(p.percent - last_progress)
            progress_bar.set_description(p.task_description)
            last_progress = p.percent

        h.convert_title(
            video_source,
            video_destination,
            "main",
            {"preset": preset_name, "preset_files": [preset_path]},
            progress_handler=update_progress,
        )
