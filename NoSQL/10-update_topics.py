#!/usr/bin/env python3
"""Module that updates the topics of a school."""


def update_topics(mongo_collection, name, topics):
    """Replace the topics of every school that has the given name."""
    mongo_collection.update_many(
        {"name": name},
        {"$set": {"topics": topics}}
    )
