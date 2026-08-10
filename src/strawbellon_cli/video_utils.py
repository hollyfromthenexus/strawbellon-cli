from pathlib import Path

import ffmpeg
from ffmpeg_progress_yield import FfmpegProgress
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


def convert_video_to_archival(video_source: Path, video_destination: Path) -> None:

    ffmpeg_command = (
        ffmpeg.input(str(video_source.absolute()))
        .filter(
            "scale",
            "min(1920,iw)",
            "min(1080,ih)",
            force_original_aspect_ratio="decrease",
        )
        .filter("yadif")  # decomb.
        .output(
            str(video_destination.absolute()),
            map="0:a",
            vcodec="libsvtav1",
            preset=4,
            crf=33,
            **{"svtav1-params": "tune=0:film-grain=8:enable-overlays=1"},
            r=30,
            acodec="libopus",
            audio_bitrate="96k",
            ac=2,
        )
        # Convert the above into a string which represents the ffmpeg command.
        .compile()
    )

    with (
        FfmpegProgress(ffmpeg_command) as ffmpeg_progress,
        tqdm(
            total=100, unit="%", bar_format=progress_bar_fmt, desc="Converting"
        ) as progress_bar,
    ):
        for new_progress in ffmpeg_progress.run_command_with_progress():
            progress_bar.update(new_progress - progress_bar.n)
