"""
YouTube search utility using yt-dlp.
Replaces youtube-search-python which breaks on newer requests versions
due to the deprecated 'proxies' keyword argument.
"""
import yt_dlp
from loguru import logger


def search_youtube(query: str, limit: int = 5) -> list[dict]:
    """
    Search YouTube and return top results.
    
    Returns a list of dicts with keys:
        id, title, link, thumbnail, duration, channel
    """
    results = []
    logger.debug(f"search_youtube: querying '{query}' (limit={limit})")

    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "extract_flat": True,          # don't download, just metadata
        "skip_download": True,
        "default_search": f"ytsearch{limit}",
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"ytsearch{limit}:{query}", download=False)
            entries = info.get("entries", [])

        logger.debug(f"search_youtube: raw entries count = {len(entries)}")

        for entry in entries:
            if not entry:
                continue
            vid_id = entry.get("id", "")
            title  = entry.get("title", "Unknown")
            thumb  = (
                entry.get("thumbnail")
                or f"https://i.ytimg.com/vi/{vid_id}/hqdefault.jpg"
            )
            results.append({
                "id":        vid_id,
                "title":     title,
                "link":      f"https://www.youtube.com/watch?v={vid_id}",
                "thumbnail": thumb,
                "duration":  entry.get("duration_string", ""),
                "channel":   entry.get("channel", entry.get("uploader", "")),
            })
            logger.debug(f"  → [{len(results)}] {vid_id}: {title[:60]}")

    except Exception as e:
        logger.exception(f"search_youtube: error: {e}")

    logger.info(f"search_youtube: returning {len(results)} results for '{query}'")
    return results


if __name__ == "__main__":
    # Quick smoke-test
    import json
    res = search_youtube("machine learning tutorial", 3)
    print(json.dumps(res, indent=2))
