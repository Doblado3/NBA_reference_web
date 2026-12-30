def fetch_arena_id(mapping_dict: dict[str, int], full_name: str) -> int | None:
    if not full_name:
        return None
    return mapping_dict.get(full_name)