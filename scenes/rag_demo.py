"""RAG pipeline diagram — Session 5 deliverable.

Shows a Retrieval-Augmented Generation pipeline:
  [Query] → [Retriever] → [Context]
                               ↓
                           [LLM] → [Answer]

With Hero character, Box/Connector diagram primitives, pulse effect on LLM.
"""
from pixelreel import Scene
from pixelreel.primitives.text import PixelText
from pixelreel.primitives.diagram import Box, Connector
from pixelreel.actions.fade import FadeIn
from pixelreel.actions.effects import Pulse
from pixelreel.timeline import Sequence, Wait
from scenes.shared.characters import Hero

scene = Scene(name="rag_demo", duration=6.0)

# ── Title ────────────────────────────────────────────────────────────────────
title = PixelText("RAG PIPELINE", x=70, y=8, color="accent", scale=1)

# ── Boxes ────────────────────────────────────────────────────────────────────
b_query     = Box(x=10,  y=60,  w=58, h=22, label="QUERY",     color="steel",  text_scale=1)
b_retriever = Box(x=100, y=60,  w=70, h=22, label="RETRIEVER", color="teal",   text_scale=1)
b_context   = Box(x=100, y=115, w=70, h=22, label="CONTEXT",   color="teal",   text_scale=1)
b_llm       = Box(x=210, y=88,  w=45, h=22, label="LLM",       color="purple", text_scale=1)
b_answer    = Box(x=210, y=140, w=45, h=22, label="ANSWER",    color="amber",  text_color="ink", text_scale=1)

# ── Connectors (drawn after boxes so they appear on top of borders) ──────────
c1 = Connector(b_query,     b_retriever, color="white")
c2 = Connector(b_retriever, b_context,   color="white")
c3 = Connector(b_context,   b_llm,       color="white")
c4 = Connector(b_llm,       b_answer,    color="accent")

# ── Hero ──────────────────────────────────────────────────────────────────────
hero = Hero(x=260, y=20, scale=2)

# ── Add everything ───────────────────────────────────────────────────────────
scene.add(title, b_query, b_retriever, b_context, b_llm, b_answer,
          c1, c2, c3, c4, hero)

# Hide connectors initially (alpha=0 via FadeIn starting at 1.0)
for c in (c1, c2, c3, c4):
    c.alpha = 0.0
    c._capture_init(x=0.0, y=0.0, alpha=0.0, visible=True)

# ── Timeline ─────────────────────────────────────────────────────────────────
# Boxes fade in sequentially
scene.at(0.0, FadeIn(b_query,     duration=0.4))
scene.at(0.5, FadeIn(b_retriever, duration=0.4))
scene.at(1.0, FadeIn(c1,          duration=0.3))

scene.at(1.3, FadeIn(b_context,   duration=0.4))
scene.at(1.7, FadeIn(c2,          duration=0.3))

scene.at(2.0, FadeIn(b_llm,       duration=0.4))
scene.at(2.4, FadeIn(c3,          duration=0.3))

scene.at(2.7, FadeIn(b_answer,    duration=0.4))
scene.at(3.1, FadeIn(c4,          duration=0.3))

# LLM pulses to show it's "thinking"
scene.at(3.5, Pulse(b_llm, amplitude=0.4, frequency=2.0, duration=2.5))

# Hero waves at the end
scene.at(4.5, hero.wave(times=1))
