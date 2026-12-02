"""Opening hook for each combined video (Dec 2 format): payoff first, then a short title slide.
Reads INTRO (json: course, unit, part, topics, hook_q, frame) and TIMINGS."""
import json, os
from cs_common import *
class Intro(Lesson):
    def construct(self):
        d = json.load(open(os.environ["INTRO"]))
        self.seg(0)
        q = VGroup(*[txt(l, 0.95, ON, weight=BOLD) for l in d["hook_q"].split("\n")]).arrange(DOWN, buff=0.18).to_edge(UP, buff=0.45)
        if q.width > 11: q.scale_to_fit_width(11)
        img = ImageMobject(d["frame"]).scale_to_fit_height(4.1)
        frame = SurroundingRectangle(img, color=HL, stroke_width=4, buff=0.04, corner_radius=0.1)
        tag = txt(d.get("hook_tag", "By the end, you'll build this"), 0.45, HL, weight=BOLD)
        g = Group(Group(img, frame), tag).arrange(DOWN, buff=0.22).next_to(q, DOWN, buff=0.35)
        self.play(LaggedStart(*[FadeIn(l, shift=DOWN*0.2) for l in q], lag_ratio=0.5), run_time=1.0)
        self.wait(1.2)
        self.play(FadeIn(img, scale=0.92), Create(frame), run_time=0.9)
        self.play(FadeIn(tag, shift=UP*0.15), run_time=0.5)
        self.play(Indicate(frame, color=ON, scale_factor=1.02), run_time=1.0)
        self.end_seg(clear=True)
        self.seg(1)
        brand = txt(CHANNEL, 0.42, MUTED).to_edge(UP, buff=0.55)
        course = txt(d["course"], 0.62, ACC, weight=BOLD).next_to(brand, DOWN, buff=0.45)
        unit = txt(d["unit"], 1.0, INK, weight=BOLD).next_to(course, DOWN, buff=0.3)
        if unit.width > 11.5: unit.scale_to_fit_width(11.5)
        part = txt(d["part"], 0.6, ON).next_to(unit, DOWN, buff=0.3)
        bar = Line(LEFT*4, RIGHT*4, color=ACC, stroke_width=3).next_to(part, DOWN, buff=0.35)
        topics = VGroup(*[txt(t, 0.42, MUTED) for t in d["topics"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        m = ImageMobject(MASCOT).scale_to_fit_height(2.6)
        row = Group(m, topics).arrange(RIGHT, buff=0.8).next_to(bar, DOWN, buff=0.35)
        self.play(FadeIn(brand), FadeIn(course, shift=DOWN*0.2), Write(unit), FadeIn(part, shift=UP*0.2), Create(bar), run_time=1.0)
        self.play(FadeIn(m, shift=RIGHT*0.3), LaggedStart(*[FadeIn(t, shift=LEFT*0.2) for t in topics], lag_ratio=0.2), run_time=1.2)
        self.end_seg(clear=True)
