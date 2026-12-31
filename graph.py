import os
import dotenv
from typing import TypedDict
from langgraph.graph import StateGraph, START


class Essay(TypedDict):
    topic: str
    content: str | None
    score: float | None


essay = Essay(topic='This is the topic',
              content='this is the content', score=2.2)


def write_essay(essay: Essay):
    return {
        'content': f"This essay is about {essay['topic']}"
    }


def score_essay(essay: Essay):
    return {
        'score': 10
    }


# strat -> writeessay -> score_essay
builder = StateGraph(Essay)

builder.add_node(write_essay)
builder.add_node(score_essay)

builder.add_edge(START, 'write_essay')
builder.add_edge('write_essay', 'score_essay')

graph = builder.compile()

state = graph.invoke({
    'topic': 'programming',
    'content': None,
    'score': None

})

print(state)
