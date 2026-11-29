"""Generate crisp, readable flowchart PNG images for all major Unit 2 operations."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "docs" / "images"

# Color palette (high-contrast, print-safe)
COLORS = {
    "bg": "#F8FAFC",
    "start_fill": "#E6F7EE",
    "start_edge": "#1E8449",
    "stop_fill": "#FDEDEC",
    "stop_edge": "#C0392B",
    "io_fill": "#EBF5FB",
    "io_edge": "#2471A3",
    "proc_fill": "#F4ECF7",
    "proc_edge": "#7D3C98",
    "dec_fill": "#FEF9E7",
    "dec_edge": "#B7950B",
    "text": "#1E293B",
    "line": "#334155",
    "yes": "#1E8449",
    "no": "#C0392B",
}


def _setup_canvas(title: str, width: float = 11.0, height: float = 11.5, xlim=(0, 100), ylim=(0, 100)):
    fig, ax = plt.subplots(figsize=(width, height), dpi=180)
    fig.patch.set_facecolor(COLORS["bg"])
    ax.set_facecolor(COLORS["bg"])
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")
    ax.text(
        (xlim[0] + xlim[1]) / 2,
        ylim[1] - 3.0,
        title,
        ha="center",
        va="center",
        fontsize=15,
        fontweight="bold",
        color="#0F172A",
    )
    return fig, ax


def draw_terminal(ax, x: float, y: float, w: float, h: float, text: str, kind: str = "start"):
    fill = COLORS["start_fill"] if kind == "start" else COLORS["stop_fill"]
    edge = COLORS["start_edge"] if kind == "start" else COLORS["stop_edge"]
    box = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle=f"round,pad=0.3,rounding_size={h / 2}",
        facecolor=fill,
        edgecolor=edge,
        linewidth=2.0,
    )
    ax.add_patch(box)
    ax.text(x, y, text, ha="center", va="center", fontsize=10.5, fontweight="bold", color=COLORS["text"])


def draw_process(ax, x: float, y: float, w: float, h: float, text: str):
    box = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle="round,pad=0.2,rounding_size=1.0",
        facecolor=COLORS["proc_fill"],
        edgecolor=COLORS["proc_edge"],
        linewidth=1.8,
    )
    ax.add_patch(box)
    ax.text(x, y, text, ha="center", va="center", fontsize=10, fontweight="normal", color=COLORS["text"])


def draw_io(ax, x: float, y: float, w: float, h: float, text: str):
    skew = 2.6
    pts = [
        (x - w / 2 + skew, y + h / 2),
        (x + w / 2 + skew, y + h / 2),
        (x + w / 2 - skew, y - h / 2),
        (x - w / 2 - skew, y - h / 2),
    ]
    poly = Polygon(pts, closed=True, facecolor=COLORS["io_fill"], edgecolor=COLORS["io_edge"], linewidth=1.8)
    ax.add_patch(poly)
    ax.text(x, y, text, ha="center", va="center", fontsize=10, fontweight="normal", color=COLORS["text"])


def draw_decision(ax, x: float, y: float, w: float, h: float, text: str):
    pts = [
        (x, y + h / 2),
        (x + w / 2, y),
        (x, y - h / 2),
        (x - w / 2, y),
    ]
    poly = Polygon(pts, closed=True, facecolor=COLORS["dec_fill"], edgecolor=COLORS["dec_edge"], linewidth=1.9)
    ax.add_patch(poly)
    ax.text(x, y, text, ha="center", va="center", fontsize=9.8, fontweight="bold", color=COLORS["text"])


def draw_arrow(ax, p1: tuple[float, float], p2: tuple[float, float]):
    ax.annotate(
        "",
        xy=p2,
        xytext=p1,
        arrowprops=dict(arrowstyle="-|>,head_width=0.45,head_length=0.7", color=COLORS["line"], lw=1.7),
    )


def draw_polyline_arrow(ax, pts: list[tuple[float, float]]):
    xs = [p[0] for p in pts[:-1]]
    ys = [p[1] for p in pts[:-1]]
    ax.plot(xs, ys, color=COLORS["line"], lw=1.7)
    draw_arrow(ax, pts[-2], pts[-1])


def label_branch(ax, x: float, y: float, text: str, kind: str = "yes"):
    color = COLORS["yes"] if kind == "yes" else COLORS["no"]
    ax.text(x, y, text, ha="center", va="center", fontsize=9.5, fontweight="bold", color=color,
            bbox=dict(boxstyle="round,pad=0.2", facecolor=COLORS["bg"], edgecolor="none"))


def save_fig(fig, filename: str):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT_DIR / filename, bbox_inches="tight", dpi=180)
    plt.close(fig)


def make_01_add_book():
    fig, ax = _setup_canvas("Flowchart 1: Add a New Book", width=11, height=11.5)
    cx = 40
    draw_terminal(ax, cx, 90, 22, 5.5, "START", "start")
    draw_io(ax, cx, 78, 36, 7.5, "READ book_id, title, author,\ncategory, isbn, price")
    draw_decision(ax, cx, 62, 30, 12, "Book ID already\nin catalogue?")
    draw_io(ax, 78, 62, 28, 7, 'DISPLAY\n"Book already exists"')

    draw_decision(ax, cx, 43, 30, 12, "Inputs & ISBN-13\nvalid (price >= 0)?")
    draw_io(ax, 78, 43, 28, 7, 'DISPLAY\n"Invalid input error"')

    draw_process(ax, cx, 26, 38, 8, "Create book dict (with ISBN tuple)\nAppend to library & catalogue")
    draw_io(ax, cx, 14, 34, 6.5, 'DISPLAY\n"Book added successfully"')
    draw_terminal(ax, cx, 4, 22, 5.5, "STOP", "stop")

    draw_arrow(ax, (cx, 87.1), (cx, 81.9))
    draw_arrow(ax, (cx, 74.1), (cx, 68.2))
    draw_arrow(ax, (cx + 15.2, 62), (61.5, 62))
    label_branch(ax, 57.8, 64.5, "Yes", "no")

    draw_arrow(ax, (cx, 55.8), (cx, 49.2))
    label_branch(ax, cx + 3.5, 53.0, "No", "yes")

    draw_arrow(ax, (cx + 15.2, 43), (61.5, 43))
    label_branch(ax, 57.8, 45.5, "No", "no")

    draw_arrow(ax, (cx, 36.8), (cx, 30.2))
    label_branch(ax, cx + 3.5, 34.0, "Yes", "yes")

    draw_arrow(ax, (cx, 21.8), (cx, 17.4))
    draw_arrow(ax, (cx, 10.6), (cx, 7.0))

    draw_polyline_arrow(ax, [(92, 62), (96, 62), (96, 4), (51.5, 4)])
    draw_polyline_arrow(ax, [(92, 43), (96, 43)])
    save_fig(fig, "flowchart_01_add_book.png")


def make_02_search_by_title():
    fig, ax = _setup_canvas("Flowchart 2: Search for a Book by Title", width=11, height=11.5)
    cx = 40
    draw_terminal(ax, cx, 90, 22, 5.5, "START", "start")
    draw_io(ax, cx, 79, 32, 6.5, "READ search_title")
    draw_process(ax, cx, 67, 32, 6.5, "SET matches = []\nCLEAN & lowercase query")
    draw_decision(ax, cx, 52, 30, 11.5, "More books left\nin library?")
    draw_decision(ax, cx, 34, 32, 12, "query in\nbook['title'].lower()?")
    draw_process(ax, 76, 34, 28, 7, "APPEND book\nto matches")

    draw_decision(ax, 76, 52, 26, 11, "Is matches\nempty?")
    draw_io(ax, 76, 70, 28, 7, 'DISPLAY\n"Book Not Found"')
    draw_io(ax, 76, 16, 28, 7, "DISPLAY all\nmatching books")
    draw_terminal(ax, cx, 8, 22, 5.5, "STOP", "stop")

    draw_arrow(ax, (cx, 87.1), (cx, 82.4))
    draw_arrow(ax, (cx, 75.6), (cx, 70.4))
    draw_arrow(ax, (cx, 63.6), (cx, 57.9))

    # More books? Yes -> check title
    draw_arrow(ax, (cx, 46.1), (cx, 40.2))
    label_branch(ax, cx + 3.5, 43.5, "Yes", "yes")

    # Title matches? Yes -> append -> loop back
    draw_arrow(ax, (cx + 16.2, 34), (61.8, 34))
    label_branch(ax, 58.0, 36.4, "Yes", "yes")
    draw_polyline_arrow(ax, [(76, 30.3), (76, 23), (18, 23), (18, 52), (24.8, 52)])

    # Title matches? No -> loop back
    draw_polyline_arrow(ax, [(cx, 27.8), (cx, 23)])
    label_branch(ax, cx - 3.8, 25.8, "No", "no")

    # More books? No -> empty check
    draw_arrow(ax, (cx + 15.2, 52), (62.8, 52))
    label_branch(ax, 58.2, 54.4, "No", "no")

    # Empty? Yes -> Not Found; No -> Display matches
    draw_arrow(ax, (76, 57.7), (76, 66.3))
    label_branch(ax, 79.3, 61.8, "Yes", "no")
    draw_arrow(ax, (76, 46.3), (76, 40))  # wait: avoid crossing append box!
    # Route Empty? No to right edge around append box!
    fig.clf()
    plt.close(fig)

    # Redraw cleanly with zero crossings
    fig, ax = _setup_canvas("Flowchart 2: Search for a Book by Title", width=11, height=11.5)
    cx = 34
    draw_terminal(ax, cx, 90, 22, 5.5, "START", "start")
    draw_io(ax, cx, 79, 32, 6.5, "READ search_title")
    draw_process(ax, cx, 67, 32, 6.5, "SET matches = []\nNormalize query to lowercase")
    draw_decision(ax, cx, 52, 28, 11.5, "More books in\nlibrary list?")
    draw_decision(ax, cx, 33, 30, 12, "query in\nbook['title'].lower()?")
    draw_process(ax, cx, 15, 28, 6.5, "APPEND book to matches")

    # Right branch (after loop finishes)
    rx = 76
    draw_decision(ax, rx, 52, 26, 11, "len(matches)\n== 0?")
    draw_io(ax, rx, 71, 26, 6.8, 'DISPLAY\n"Book Not Found"')
    draw_io(ax, rx, 33, 28, 7.0, "DISPLAY all records\nin matches")
    draw_terminal(ax, rx, 13, 22, 5.5, "STOP", "stop")

    draw_arrow(ax, (cx, 87.1), (cx, 82.4))
    draw_arrow(ax, (cx, 75.6), (cx, 70.4))
    draw_arrow(ax, (cx, 63.6), (cx, 57.9))

    draw_arrow(ax, (cx, 46.1), (cx, 39.2))
    label_branch(ax, cx + 3.5, 43.0, "Yes", "yes")

    draw_arrow(ax, (cx, 26.8), (cx, 18.4))
    label_branch(ax, cx + 3.5, 22.8, "Yes", "yes")

    # Loop back from append and from No branch
    draw_polyline_arrow(ax, [(cx - 14.2, 15), (11, 15), (11, 52), (cx - 14.2, 52)])
    draw_polyline_arrow(ax, [(cx - 15.2, 33), (11, 33)])
    label_branch(ax, 15.5, 35.4, "No", "no")

    # Exit loop -> Empty check
    draw_arrow(ax, (cx + 14.2, 52), (rx - 13.2, 52))
    label_branch(ax, 54.5, 54.5, "No", "no")

    draw_arrow(ax, (rx, 57.7), (rx, 67.4))
    label_branch(ax, rx + 3.5, 62.5, "Yes", "no")

    draw_arrow(ax, (rx, 46.3), (rx, 36.7))
    label_branch(ax, rx + 3.5, 41.8, "No", "yes")

    draw_arrow(ax, (rx, 29.3), (rx, 15.9))
    draw_polyline_arrow(ax, [(rx + 13.2, 71), (95, 71), (95, 13), (rx + 11.2, 13)])
    save_fig(fig, "flowchart_02_search_by_title.png")


def make_03_update_book():
    fig, ax = _setup_canvas("Flowchart 3: Update Book Details", width=11, height=11.5)
    cx = 40
    draw_terminal(ax, cx, 90, 22, 5.5, "START", "start")
    draw_io(ax, cx, 79, 32, 6.5, "READ book_id")
    draw_decision(ax, cx, 64, 30, 11.5, "book_id exists in\ncatalogue dict?")
    draw_io(ax, 78, 64, 26, 6.8, 'DISPLAY\n"Book Not Found"')

    draw_io(ax, cx, 48, 34, 7.0, "READ field_to_update,\nnew_value")
    draw_decision(ax, cx, 33, 30, 11.5, "Field & new_value\nvalid?")
    draw_io(ax, 78, 33, 26, 6.8, 'DISPLAY\n"Invalid field or value"')

    draw_process(ax, cx, 18, 36, 7.0, "catalogue[book_id].update(...)\nSync available/borrowed lists")
    draw_io(ax, cx, 8.5, 32, 5.8, 'DISPLAY "Book updated"')
    draw_terminal(ax, 78, 8.5, 22, 5.5, "STOP", "stop")

    draw_arrow(ax, (cx, 87.1), (cx, 82.4))
    draw_arrow(ax, (cx, 75.6), (cx, 69.9))
    draw_arrow(ax, (cx + 15.2, 64), (63.2, 64))
    label_branch(ax, 58.8, 66.4, "No", "no")

    draw_arrow(ax, (cx, 58.1), (cx, 51.7))
    label_branch(ax, cx + 3.5, 55.2, "Yes", "yes")

    draw_arrow(ax, (cx, 44.3), (cx, 38.9))
    draw_arrow(ax, (cx + 15.2, 33), (63.2, 33))
    label_branch(ax, 58.8, 35.4, "No", "no")

    draw_arrow(ax, (cx, 27.1), (cx, 21.7))
    label_branch(ax, cx + 3.5, 24.6, "Yes", "yes")

    draw_arrow(ax, (cx, 14.3), (cx, 11.5))
    draw_arrow(ax, (cx + 16.5, 8.5), (66.8, 8.5))
    draw_polyline_arrow(ax, [(91.5, 64), (96, 64), (96, 8.5), (89.2, 8.5)])
    draw_polyline_arrow(ax, [(91.5, 33), (96, 33)])
    save_fig(fig, "flowchart_03_update_book.png")


def make_04_remove_duplicate_categories():
    fig, ax = _setup_canvas("Flowchart 4: Remove Duplicate Categories (Set)", width=10.5, height=10.5)
    cx = 50
    draw_terminal(ax, cx, 89, 24, 5.8, "START", "start")
    draw_process(ax, cx, 76, 40, 7.0, "CREATE empty list all_categories = []")
    draw_decision(ax, cx, 60, 32, 12.0, "More books in\nlibrary list?")
    draw_process(ax, 81, 60, 26, 7.5, "APPEND book['category']\nto all_categories")
    draw_process(ax, cx, 41, 44, 7.5, "SET unique_categories = set(all_categories)\n(Duplicates discarded automatically)")
    draw_io(ax, cx, 26, 38, 7.0, "DISPLAY sorted(unique_categories)")
    draw_terminal(ax, cx, 12, 24, 5.8, "STOP", "stop")

    draw_arrow(ax, (cx, 86.0), (cx, 79.7))
    draw_arrow(ax, (cx, 72.3), (cx, 66.2))
    draw_arrow(ax, (cx + 16.2, 60), (67.8, 60))
    label_branch(ax, 63.2, 62.5, "Yes", "yes")
    draw_polyline_arrow(ax, [(81, 63.9), (81, 70), (50, 70)])

    draw_arrow(ax, (cx, 53.8), (cx, 44.9))
    label_branch(ax, cx + 3.6, 49.8, "No", "no")
    draw_arrow(ax, (cx, 37.1), (cx, 29.7))
    draw_arrow(ax, (cx, 22.3), (cx, 15.1))
    save_fig(fig, "flowchart_04_remove_duplicate_categories.png")


def make_05_count_available_books():
    fig, ax = _setup_canvas("Flowchart 5: Count Available Books", width=11, height=11.2)
    cx = 42
    draw_terminal(ax, cx, 89, 22, 5.5, "START", "start")
    draw_process(ax, cx, 77, 30, 6.5, "SET available_count = 0")
    draw_decision(ax, cx, 61, 30, 12.0, "More books in\nlibrary list?")
    draw_decision(ax, cx, 40, 32, 12.0, "book['available']\n== True?")
    draw_process(ax, cx, 21, 36, 6.8, "available_count = available_count + 1")

    rx = 79
    draw_io(ax, rx, 61, 28, 7.0, "DISPLAY available_count")
    draw_terminal(ax, rx, 40, 22, 5.5, "STOP", "stop")

    draw_arrow(ax, (cx, 86.1), (cx, 80.4))
    draw_arrow(ax, (cx, 73.6), (cx, 67.2))
    draw_arrow(ax, (cx, 54.8), (cx, 46.2))
    label_branch(ax, cx + 3.5, 50.8, "Yes", "yes")

    draw_arrow(ax, (cx, 33.8), (cx, 24.6))
    label_branch(ax, cx + 3.5, 29.6, "Yes", "yes")

    # Loop back from increment and from No branch
    draw_polyline_arrow(ax, [(cx - 18.2, 21), (14, 21), (14, 61), (cx - 15.2, 61)])
    draw_polyline_arrow(ax, [(cx - 16.2, 40), (14, 40)])
    label_branch(ax, 19.5, 42.5, "No", "no")

    draw_arrow(ax, (cx + 15.2, 61), (63.2, 61))
    label_branch(ax, 59.5, 63.4, "No", "no")
    draw_arrow(ax, (rx, 57.3), (rx, 43.0))
    save_fig(fig, "flowchart_05_count_available_books.png")


def make_06_find_by_author():
    fig, ax = _setup_canvas("Flowchart 6: Find Books by Author", width=11, height=11.5)
    cx = 34
    draw_terminal(ax, cx, 90, 22, 5.5, "START", "start")
    draw_io(ax, cx, 79, 32, 6.5, "READ author_name")
    draw_process(ax, cx, 67, 32, 6.5, "SET matches = []\nNormalize author_name")
    draw_decision(ax, cx, 52, 28, 11.5, "More books in\nlibrary list?")
    draw_decision(ax, cx, 33, 30, 12.0, "author_name in\nbook['author'].lower()?")
    draw_process(ax, cx, 15, 28, 6.5, "APPEND book to matches")

    rx = 76
    draw_decision(ax, rx, 52, 26, 11.0, "len(matches)\n== 0?")
    draw_io(ax, rx, 71, 28, 7.0, 'DISPLAY "No books\nfound for this author"')
    draw_io(ax, rx, 33, 28, 7.0, "DISPLAY all books\nin matches")
    draw_terminal(ax, rx, 13, 22, 5.5, "STOP", "stop")

    draw_arrow(ax, (cx, 87.1), (cx, 82.4))
    draw_arrow(ax, (cx, 75.6), (cx, 70.4))
    draw_arrow(ax, (cx, 63.6), (cx, 57.9))

    draw_arrow(ax, (cx, 46.1), (cx, 39.2))
    label_branch(ax, cx + 3.5, 43.0, "Yes", "yes")

    draw_arrow(ax, (cx, 26.8), (cx, 18.4))
    label_branch(ax, cx + 3.5, 22.8, "Yes", "yes")

    draw_polyline_arrow(ax, [(cx - 14.2, 15), (11, 15), (11, 52), (cx - 14.2, 52)])
    draw_polyline_arrow(ax, [(cx - 15.2, 33), (11, 33)])
    label_branch(ax, 15.5, 35.4, "No", "no")

    draw_arrow(ax, (cx + 14.2, 52), (rx - 13.2, 52))
    label_branch(ax, 54.5, 54.5, "No", "no")

    draw_arrow(ax, (rx, 57.7), (rx, 67.3))
    label_branch(ax, rx + 3.5, 62.5, "Yes", "no")

    draw_arrow(ax, (rx, 46.3), (rx, 36.7))
    label_branch(ax, rx + 3.5, 41.8, "No", "yes")

    draw_arrow(ax, (rx, 29.3), (rx, 15.9))
    draw_polyline_arrow(ax, [(rx + 14.5, 71), (95, 71), (95, 13), (rx + 11.2, 13)])
    save_fig(fig, "flowchart_06_find_by_author.png")


def make_07_sort_books_alphabetically():
    fig, ax = _setup_canvas("Flowchart 7: Sort Books Alphabetically", width=10.5, height=10.5)
    cx = 50
    draw_terminal(ax, cx, 89, 24, 5.8, "START", "start")
    draw_decision(ax, cx, 74, 30, 12.0, "Is library\nlist empty?")
    draw_io(ax, 82, 74, 26, 7.0, 'DISPLAY\n"No books in library"')

    draw_process(ax, cx, 55, 42, 7.5, "EXTRACT titles = [b['title'] for b in library]\n(or copy book records)")
    draw_process(ax, cx, 40, 42, 7.5, "SORT titles alphabetically\nusing key=str.lower")
    draw_io(ax, cx, 25, 38, 7.0, "DISPLAY sorted titles / records")
    draw_terminal(ax, cx, 11, 24, 5.8, "STOP", "stop")

    draw_arrow(ax, (cx, 86.0), (cx, 80.2))
    draw_arrow(ax, (cx + 15.2, 74), (67.5, 74))
    label_branch(ax, 63.8, 76.5, "Yes", "no")

    draw_arrow(ax, (cx, 67.8), (cx, 58.9))
    label_branch(ax, cx + 3.6, 63.8, "No", "yes")

    draw_arrow(ax, (cx, 51.1), (cx, 43.9))
    draw_arrow(ax, (cx, 36.1), (cx, 28.7))
    draw_arrow(ax, (cx, 21.3), (cx, 14.1))
    draw_polyline_arrow(ax, [(82, 70.3), (82, 11), (62.2, 11)])
    save_fig(fig, "flowchart_07_sort_books_alphabetically.png")


def make_08_borrow_return_book():
    fig, ax = _setup_canvas(
        "Flowchart 8: Borrow & Return Book (Availability)",
        width=14.0,
        height=11.5,
        xlim=(0, 126),
        ylim=(0, 100),
    )
    cx = 60
    draw_terminal(ax, cx, 91, 24, 5.2, "START", "start")
    draw_io(ax, cx, 81, 38, 6.2, "READ action ('borrow' / 'return')\nAND book_id")
    draw_decision(ax, cx, 67, 30, 11.0, "book_id exists in\ncatalogue dict?")
    draw_io(ax, 99, 67, 24, 6.5, 'DISPLAY\n"Book Not Found"')

    draw_decision(ax, cx, 50, 30, 11.0, "action ==\n'borrow'?")

    # Left: Borrow
    lx = 36
    draw_decision(ax, lx, 34, 24, 11.0, "book['available']\n== True?")
    draw_process(ax, lx, 18, 32, 7.0, "book['available'] = False\nRegister member_id in Set")
    draw_io(ax, 10, 34, 16, 6.5, 'DISPLAY\n"Out of stock"')

    # Right: Return
    rx = 84
    draw_decision(ax, rx, 34, 24, 11.0, "book['available']\n== False?")
    draw_process(ax, rx, 18, 32, 7.0, "book['available'] = True\nSync availability lists")
    draw_io(ax, 109, 34, 18, 6.5, 'DISPLAY\n"Already in stock"')

    draw_terminal(ax, cx, 6, 24, 5.2, "STOP", "stop")

    draw_arrow(ax, (cx, 88.3), (cx, 84.3))
    draw_arrow(ax, (cx, 77.7), (cx, 72.7))
    draw_arrow(ax, (cx + 15.2, 67), (85.2, 67))
    label_branch(ax, 80.0, 69.5, "No", "no")

    draw_arrow(ax, (cx, 61.3), (cx, 55.7))
    label_branch(ax, cx + 3.4, 58.6, "Yes", "yes")

    # Borrow vs Return split
    draw_polyline_arrow(ax, [(cx - 15.2, 50), (lx, 50), (lx, 39.7)])
    label_branch(ax, 42.0, 52.4, "Yes (Borrow)", "yes")

    draw_polyline_arrow(ax, [(cx + 15.2, 50), (rx, 50), (rx, 39.7)])
    label_branch(ax, 78.0, 52.4, "No (Return)", "no")

    # Borrow branches
    draw_arrow(ax, (lx, 28.3), (lx, 21.7))
    label_branch(ax, lx + 3.2, 25.4, "Yes", "yes")
    draw_arrow(ax, (lx - 12.2, 34), (19.5, 34))
    label_branch(ax, 21.5, 36.6, "No", "no")

    # Return branches
    draw_arrow(ax, (rx, 28.3), (rx, 21.7))
    label_branch(ax, rx + 3.2, 25.4, "Yes", "yes")
    draw_arrow(ax, (rx + 12.2, 34), (98.5, 34))
    label_branch(ax, 97.5, 36.6, "No", "no")

    # Converge to STOP
    draw_polyline_arrow(ax, [(lx, 14.3), (lx, 6), (cx - 12.2, 6)])
    draw_polyline_arrow(ax, [(rx, 14.3), (rx, 6), (cx + 12.2, 6)])
    draw_polyline_arrow(ax, [(10, 30.6), (10, 6), (36, 6)])
    draw_polyline_arrow(ax, [(109, 30.6), (109, 6), (84, 6)])
    draw_polyline_arrow(ax, [(112.5, 67), (123, 67), (123, 6), (109, 6)])
    save_fig(fig, "flowchart_08_borrow_return_book.png")


def make_09_main_menu():
    fig, ax = _setup_canvas("Flowchart 9: Main Menu Application Loop", width=12.0, height=11.0, xlim=(0, 108), ylim=(0, 100))
    cx = 54
    draw_terminal(ax, cx, 90, 24, 5.5, "START", "start")
    draw_process(ax, cx, 78, 50, 7.0, "Load books_sample.json & readers_sample.json\nInitialize Lists, Sets, Tuples, Dict Catalogue")
    draw_io(ax, cx, 64, 44, 7.0, "DISPLAY Main Menu (Options 0 - 13)\nREAD user choice")
    draw_decision(ax, cx, 49, 28, 11.0, "choice == '0'\n(Exit)?")

    draw_process(ax, 27, 30, 44, 11.5, "1-4: Display / Add / Search / Update\n5-8: Dedup Sets / Count / Author / Sort\n9-13: Borrow / Genre / Sets / Demos / Report")
    draw_io(ax, 88, 49, 24, 6.8, 'DISPLAY\n"Goodbye!"')
    draw_terminal(ax, 88, 30, 22, 5.5, "STOP", "stop")

    draw_arrow(ax, (cx, 87.1), (cx, 81.7))
    draw_arrow(ax, (cx, 74.3), (cx, 67.7))
    draw_arrow(ax, (cx, 60.3), (cx, 54.7))

    draw_arrow(ax, (cx + 14.2, 49), (74.2, 49))
    label_branch(ax, 70.5, 51.5, "Yes", "yes")
    draw_arrow(ax, (88, 45.4), (88, 33.0))

    draw_polyline_arrow(ax, [(cx - 14.2, 49), (27, 49), (27, 36.0)])
    label_branch(ax, 34.0, 51.5, "No (1-13 / Invalid)", "no")

    # Loop back from process block to menu
    draw_polyline_arrow(ax, [(27, 24.0), (27, 15), (3, 15), (3, 64), (30.0, 64)])
    save_fig(fig, "flowchart_09_main_menu_workflow.png")


def main() -> None:
    make_01_add_book()
    make_02_search_by_title()
    make_03_update_book()
    make_04_remove_duplicate_categories()
    make_05_count_available_books()
    make_06_find_by_author()
    make_07_sort_books_alphabetically()
    make_08_borrow_return_book()
    make_09_main_menu()
    print(f"Generated 9 flowchart PNG files in {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
