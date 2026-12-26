#!/usr/bin/env python3
"""Module that provides a helper function for simple pagination."""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and end indexes for the given page and page size."""
    start = (page - 1) * page_size
    end = start + page_size
    return (start, end)
