#!/usr/bin/env python3
"""Gap buffer — text editor data structure."""
import sys

class GapBuffer:
    def __init__(self, size=64):
        self.buf = [None] * size; self.gap_start = 0; self.gap_end = size
    def _grow(self):
        new = [None] * (len(self.buf) * 2)
        new[:self.gap_start] = self.buf[:self.gap_start]
        tail = len(self.buf) - self.gap_end
        new[len(new)-tail:] = self.buf[self.gap_end:]
        self.gap_end = len(new) - tail; self.buf = new
    def move_to(self, pos):
        while self.gap_start < pos:
            self.buf[self.gap_start] = self.buf[self.gap_end]
            self.gap_start += 1; self.gap_end += 1
        while self.gap_start > pos:
            self.gap_start -= 1; self.gap_end -= 1
            self.buf[self.gap_end] = self.buf[self.gap_start]
    def insert(self, s):
        for c in s:
            if self.gap_start == self.gap_end: self._grow()
            self.buf[self.gap_start] = c; self.gap_start += 1
    def delete(self, n=1):
        self.gap_end = min(self.gap_end + n, len(self.buf))
    def __str__(self):
        return "".join(c for c in self.buf[:self.gap_start] if c) + "".join(c for c in self.buf[self.gap_end:] if c)
    def __len__(self): return len(self.buf) - (self.gap_end - self.gap_start)

if __name__ == "__main__":
    gb = GapBuffer()
    gb.insert("Hello World")
    print(f"After insert: {gb}")
    gb.move_to(5); gb.insert(","); print(f"After comma:  {gb}")
    gb.move_to(0); gb.delete(5); gb.insert("Howdy"); print(f"After edit:   {gb}")
