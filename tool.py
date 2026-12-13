def run(*reviewed):
    items = {
        "photos": "逐一核對哪些 App 需要完整相簿存取",
        "location": "確認哪些 App 需要精確位置或背景定位",
        "mic": "檢查麥克風授權是否仍有用途",
        "camera": "核對相機授權與實際使用需求",
        "sharing": "檢查共享相簿與位置分享對象",
    }
    if set(reviewed) - items.keys():
        raise ValueError("Unknown category")
    return "\n".join(v for k, v in items.items() if k not in reviewed) or "自查清單已完成"


if __name__ == "__main__":
    import sys
    try:
        print(run(*sys.argv[1:]))
    except (TypeError, ValueError, OSError) as error:
        sys.exit(str(error))
