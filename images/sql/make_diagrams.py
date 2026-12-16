"""Generate the SVG diagrams used in sql-relations.md and sql-joins.md.

The data in the diagrams matches data/library.sql. Run the script from any
directory; the SVG files are written next to this script:

    python3 images/sql/make_diagrams.py

Only the Python standard library is needed.
"""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent

FONT = "Helvetica, Arial, sans-serif"
ROW_H = 26

# Colours
INK = "#1f2937"
MUTED = "#9ca3af"
LINE = "#2563eb"
MATCH_FILL = "#dbeafe"
MATCH_STROKE = "#2563eb"
NOMATCH_FILL = "#fef3c7"
NOMATCH_STROKE = "#d97706"
DROP_FILL = "#f3f4f6"
DROP_STROKE = "#d1d5db"
HEADER_FILL = "#374151"
BAD = "#dc2626"
BAD_FILL = "#fee2e2"

STYLES = {
    "match": (MATCH_FILL, MATCH_STROKE, INK),
    "nomatch": (NOMATCH_FILL, NOMATCH_STROKE, INK),
    "drop": (DROP_FILL, DROP_STROKE, MUTED),
    "plain": ("#ffffff", "#d1d5db", INK),
    "bad": (BAD_FILL, BAD, INK),
    "dup": (NOMATCH_FILL, NOMATCH_STROKE, INK),
}

# Data from data/library.sql
BOOKS = [
    (1, "1984", 3),
    (2, "Pride and Prejudice", 4),
    (3, "Murder on the Orient Express", 1),
    (4, "The Hobbit", 2),
    (5, "Good Omens", 2),
    (6, "Emma", 4),
    (7, "The Murder of Roger Ackroyd", 1),
    (8, "Dune", 3),
    (9, "Animal Farm", None),
]
GENRES = [(1, "Crime"), (2, "Fantasy"), (3, "Science fiction"), (4, "Romance"), (5, "Poetry")]
MEMBERS = [
    (1, "Anna Novak", None),
    (2, "Peter Horvath", 1),
    (3, "Lucia Kovacova", 1),
    (4, "Martin Toth", 2),
    (5, "Eva Mala", None),
    (6, "Tomas Varga", 3),
]


class Svg:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.parts = []

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=13, color=INK, anchor="start", weight="normal", italic=False):
        style = ' font-style="italic"' if italic else ""
        self.add(
            f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{color}" '
            f'text-anchor="{anchor}" font-weight="{weight}"{style}>{escape(str(s))}</text>'
        )

    def rect(self, x, y, w, h, fill, stroke, rx=0, width=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{width}"{d}/>'
        )

    def line(self, x1, y1, x2, y2, color=LINE, width=1.6, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
            f'stroke-width="{width}"{d}/>'
        )

    def curve(self, x1, y1, x2, y2, color=LINE, width=1.6, dash=None):
        """Horizontal S-curve from (x1, y1) to (x2, y2)."""
        mx = (x1 + x2) / 2
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(
            f'<path d="M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}" fill="none" '
            f'stroke="{color}" stroke-width="{width}"{d}/>'
        )
        self.add(f'<circle cx="{x1}" cy="{y1}" r="3" fill="{color}"/>')
        self.add(f'<circle cx="{x2}" cy="{y2}" r="3" fill="{color}"/>')

    def save(self, name):
        head = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}">'
        )
        bg = f'<rect width="{self.width}" height="{self.height}" fill="#ffffff"/>'
        content = head + bg + "".join(self.parts) + "</svg>\n"
        (OUT / name).write_text(content, encoding="utf-8")
        print("wrote", OUT / name)


def table(svg, x, y, title, columns, rows, styles=None, align=None):
    """Draw a table. columns = [(header, width)], rows = list of tuples.

    Returns a list of (y_center, x_left, x_right) for every row.
    """
    styles = styles or ["plain"] * len(rows)
    align = align or ["start"] * len(columns)
    total_w = sum(w for _, w in columns)
    svg.text(x, y - 8, title, size=14, weight="bold")
    svg.rect(x, y, total_w, ROW_H, HEADER_FILL, HEADER_FILL)
    cx = x
    for (header, w), al in zip(columns, align):
        tx = cx + 8 if al == "start" else cx + w - 8
        svg.text(tx, y + 17, header, color="#ffffff", weight="bold", anchor=al)
        cx += w
    centers = []
    for i, row in enumerate(rows):
        ry = y + ROW_H * (i + 1)
        fill, stroke, color = STYLES[styles[i]]
        svg.rect(x, ry, total_w, ROW_H, fill, stroke)
        cx = x
        for (header, w), value, al in zip(columns, row, align):
            shown = "NULL" if value is None else value
            italic = value is None
            c = MUTED if value is None and styles[i] != "drop" else color
            tx = cx + 8 if al == "start" else cx + w - 8
            svg.text(tx, ry + 17, shown, color=c, anchor=al, italic=italic)
            cx += w
        centers.append((ry + ROW_H / 2, x, x + total_w))
    return centers


def legend(svg, x, y, items):
    for style, label in items:
        fill, stroke, _ = STYLES[style]
        svg.rect(x, y - 11, 16, 14, fill, stroke)
        svg.text(x + 22, y, label, size=12)
        x += 30 + len(label) * 6.4


# ---------------------------------------------------------------- Venn icons

def venn(svg, cx, cy, kind, r=26, labels=("books", "genres")):
    """Two-circle icon. kind: inner, left, right, full, anti.

    The three regions are drawn as arc paths, so no clip paths or masks are needed.
    """
    ax, bx = cx - r * 0.55, cx + r * 0.55
    mx = (ax + bx) / 2
    h = (r * r - ((bx - ax) / 2) ** 2) ** 0.5
    top, bottom = f"{mx:.2f},{cy - h:.2f}", f"{mx:.2f},{cy + h:.2f}"
    a_only_path = f"M{top} A{r},{r} 0 1 0 {bottom} A{r},{r} 0 0 1 {top} Z"
    b_only_path = f"M{top} A{r},{r} 0 1 1 {bottom} A{r},{r} 0 0 0 {top} Z"
    both_path = f"M{top} A{r},{r} 0 0 1 {bottom} A{r},{r} 0 0 1 {top} Z"
    if kind in ("left", "full", "anti"):
        svg.add(f'<path d="{a_only_path}" fill="{NOMATCH_FILL}"/>')
    if kind in ("right", "full"):
        svg.add(f'<path d="{b_only_path}" fill="{NOMATCH_FILL}"/>')
    if kind in ("inner", "left", "right", "full"):
        svg.add(f'<path d="{both_path}" fill="{MATCH_FILL}"/>')
    svg.add(f'<circle cx="{ax}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.3"/>')
    svg.add(f'<circle cx="{bx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.3"/>')
    if labels:
        svg.text(ax - r * 0.35, cy + r + 15, labels[0], size=11, anchor="middle")
        svg.text(bx + r * 0.35, cy + r + 15, labels[1], size=11, anchor="middle")


# ------------------------------------------------------- books/genres joins

JOIN_INFO = {
    "inner": ("INNER JOIN", "only books that have a genre, and only genres that have books", "8 rows"),
    "left": ("LEFT JOIN", "all books; Animal Farm gets NULL for the genre", "9 rows"),
    "right": ("RIGHT JOIN", "all genres; Poetry gets NULL for the book", "9 rows"),
    "full": ("FULL JOIN", "all books and all genres; missing partners are NULL", "10 rows"),
    "anti": ("LEFT JOIN ... WHERE g.id IS NULL", "only books without a genre", "1 row"),
}


def join_diagram(kind):
    svg = Svg(780, 430)
    name, explanation, result = JOIN_INFO[kind]
    svg.text(20, 30, name, size=18, weight="bold")
    svg.text(20, 52, explanation, size=13, color="#4b5563")
    venn(svg, 715, 45, kind)

    top = 105
    keep_unmatched_left = kind in ("left", "full", "anti")
    keep_unmatched_right = kind in ("right", "full")
    keep_matched = kind != "anti"

    book_styles = []
    for _, _, gid in BOOKS:
        if gid is None:
            book_styles.append("nomatch" if keep_unmatched_left else "drop")
        else:
            book_styles.append("match" if keep_matched else "drop")
    used = {gid for _, _, gid in BOOKS if gid is not None}
    genre_styles = []
    for gid, _ in GENRES:
        if gid in used:
            genre_styles.append("match" if keep_matched else "drop")
        else:
            genre_styles.append("nomatch" if keep_unmatched_right else "drop")

    left = table(
        svg, 20, top, "books (b)",
        [("id", 40), ("title", 230), ("genre_id", 80)],
        BOOKS, book_styles, ["end", "start", "end"],
    )
    gtop = top + ROW_H * 2
    right = table(
        svg, 540, gtop, "genres (g)",
        [("id", 40), ("name", 180)],
        GENRES, genre_styles, ["end", "start"],
    )
    for i, (_, _, gid) in enumerate(BOOKS):
        if gid is None:
            continue
        j = gid - 1
        color = LINE if keep_matched else DROP_STROKE
        svg.curve(left[i][2], left[i][0], right[j][1], right[j][0], color=color)

    svg.text(445, top - 8, "ON b.genre_id = g.id", size=12, anchor="middle", color="#4b5563")

    by = top + ROW_H * (len(BOOKS) + 1) + 30
    svg.text(20, by, f"Result: {result}", size=13, weight="bold")
    legend(svg, 140, by, [
        ("match", "has a match"),
        ("nomatch", "kept without a match (other side is NULL)"),
        ("drop", "not in the result"),
    ])
    svg.save(f"join-{kind}.svg")


def venn_cheatsheet():
    svg = Svg(780, 200)
    svg.text(20, 28, "Which rows does each join keep?", size=16, weight="bold")
    items = [
        ("inner", "INNER JOIN", "matches only"),
        ("left", "LEFT JOIN", "all from the left"),
        ("right", "RIGHT JOIN", "all from the right"),
        ("full", "FULL JOIN", "all from both"),
        ("anti", "LEFT JOIN +", "WHERE right IS NULL"),
    ]
    for k, (kind, title, sub) in enumerate(items):
        cx = 85 + k * 152
        venn(svg, cx, 90, kind, r=30, labels=("left", "right"))
        svg.text(cx, 162, title, size=13, weight="bold", anchor="middle")
        svg.text(cx, 180, sub, size=12, anchor="middle", color="#4b5563")
    svg.save("join-cheatsheet.svg")


# ------------------------------------------------------------------- others

def cross_diagram():
    svg = Svg(620, 230)
    svg.text(20, 30, "CROSS JOIN: every row with every row", size=18, weight="bold")
    svg.text(20, 52, "3 sizes × 2 colors = 6 rows", size=13, color="#4b5563")
    table(svg, 20, 95, "sizes", [("size", 70)], [("S",), ("M",), ("L",)])
    table(svg, 110, 95, "colors", [("color", 80)], [("red",), ("blue",)])
    sizes = ["S", "M", "L"]
    colors = ["red", "blue"]
    gx, gy = 260, 95
    svg.text(gx, gy - 8, "result", size=14, weight="bold")
    svg.rect(gx, gy, 70, ROW_H, HEADER_FILL, HEADER_FILL)
    for j, c in enumerate(colors):
        x = gx + 70 + j * 120
        svg.rect(x, gy, 120, ROW_H, HEADER_FILL, HEADER_FILL)
        svg.text(x + 60, gy + 17, c, color="#ffffff", weight="bold", anchor="middle")
    for i, s in enumerate(sizes):
        y = gy + ROW_H * (i + 1)
        svg.rect(gx, y, 70, ROW_H, HEADER_FILL, HEADER_FILL)
        svg.text(gx + 35, y + 17, s, color="#ffffff", weight="bold", anchor="middle")
        for j, c in enumerate(colors):
            x = gx + 70 + j * 120
            svg.rect(x, y, 120, ROW_H, MATCH_FILL, MATCH_STROKE)
            svg.text(x + 60, y + 17, f"{s}, {c}", anchor="middle")
    svg.save("join-cross.svg")


def self_join_diagram():
    svg = Svg(800, 360)
    svg.text(20, 30, "SELF JOIN: the members table joined with itself", size=18, weight="bold")
    svg.text(20, 52, "ON m.recommended_by = r.id", size=13, color="#4b5563")
    styles = ["drop" if rec is None else "match" for _, _, rec in MEMBERS]
    left = table(
        svg, 20, 100, "members (m), the new member",
        [("id", 40), ("name", 170), ("recommended_by", 130)],
        MEMBERS, styles, ["end", "start", "end"],
    )
    used = {rec for _, _, rec in MEMBERS if rec is not None}
    rstyles = ["match" if mid in used else "plain" for mid, _, _ in MEMBERS]
    right = table(
        svg, 540, 100, "members (r), who recommended",
        [("id", 40), ("name", 180)],
        [(mid, name) for mid, name, _ in MEMBERS], rstyles, ["end", "start"],
    )
    for i, (_, _, rec) in enumerate(MEMBERS):
        if rec is not None:
            svg.curve(left[i][2], left[i][0], right[rec - 1][1], right[rec - 1][0])
    y = 100 + ROW_H * 7 + 30
    svg.text(20, y, "Result: 4 rows. Anna and Eva were not recommended by anyone (NULL),", size=13)
    svg.text(20, y + 20, "so the inner join leaves them out. A LEFT JOIN would keep them.", size=13)
    svg.save("join-self.svg")


def count_trap_diagram():
    svg = Svg(780, 300)
    svg.text(20, 30, "COUNT(*) or COUNT(column) after a LEFT JOIN?", size=18, weight="bold")
    svg.text(20, 52, "genres g LEFT JOIN books b ... GROUP BY g.name", size=13, color="#4b5563")

    def group(x, title, rows, count_all, count_col):
        table(svg, x, 100, title, [("g.name", 120), ("b.id", 60), ("b.title", 160)], rows,
              ["match" if r[1] is not None else "nomatch" for r in rows], ["start", "end", "start"])
        y = 100 + ROW_H * (len(rows) + 1) + 30
        svg.text(x, y, f"COUNT(*) = {count_all}", size=14, weight="bold")
        svg.text(x, y + 22, f"COUNT(b.id) = {count_col}", size=14, weight="bold")

    group(20, "group: Crime", [("Crime", 3, "Murder on the Orient…"),
                                ("Crime", 7, "The Murder of Roger…")], 2, 2)
    group(410, "group: Poetry", [("Poetry", None, None)], 1, 0)
    svg.text(410, 245, "COUNT(*) counts the row, even though it is all NULL.", size=12, color=BAD)
    svg.text(410, 263, "COUNT(b.id) skips NULL values, so it gives the right 0.", size=12, color="#065f46")
    svg.save("count-trap.svg")


def normalization_diagram():
    svg = Svg(940, 380)
    svg.text(20, 30, "One big table vs. two related tables", size=18, weight="bold")
    flat = [
        ("Murder on the Orient Express", "Crime"),
        ("The Murder of Roger Ackroyd", "Crime"),
        ("The Hobbit", "Fantasy"),
        ("Good Omens", "Fantasy"),
        ("Pride and Prejudice", "Romance"),
        ("Emma", "Romance"),
    ]
    svg.text(20, 58, "Before: the genre name is repeated in many rows", size=13, color="#4b5563")
    top = 100
    table(svg, 20, top, "books_flat", [("title", 230), ("genre", 100)], flat)
    # highlight the repeated genre cells
    for i in range(len(flat)):
        y = top + ROW_H * (i + 1)
        svg.rect(250, y, 100, ROW_H, NOMATCH_FILL, NOMATCH_STROKE)
        svg.text(258, y + 17, flat[i][1])
    svg.line(368, 190, 408, 190, width=3)
    svg.add(f'<path d="M406,181 L422,190 L406,199 z" fill="{LINE}"/>')

    svg.text(440, 58, "After: each genre is stored once; books point to it", size=13, color="#4b5563")
    books = [
        ("Murder on the Orient Express", 1),
        ("The Murder of Roger Ackroyd", 1),
        ("The Hobbit", 2),
        ("Good Omens", 2),
        ("Pride and Prejudice", 4),
        ("Emma", 4),
    ]
    left = table(svg, 440, top, "books", [("title", 230), ("genre_id", 80)], books, align=["start", "end"])
    genres = [(1, "Crime"), (2, "Fantasy"), (4, "Romance")]
    gtop = top + ROW_H * 1
    right = table(svg, 800, gtop, "genres", [("id", 34), ("name", 90)], genres, ["match"] * 3,
                  ["end", "start"])
    index = {1: 0, 2: 1, 4: 2}
    for i, (_, gid) in enumerate(books):
        svg.curve(left[i][2], left[i][0], right[index[gid]][1], right[index[gid]][0])
    svg.text(20, 320, "Renaming \"Romance\" to \"Romantic fiction\" now means changing one row, not many,", size=13)
    svg.text(20, 340, "and a typo like \"Romanse\" in one book can no longer happen.", size=13)
    svg.save("normalization.svg")


def foreign_key_diagram():
    svg = Svg(820, 330)
    svg.text(20, 30, "A foreign key points to a primary key", size=18, weight="bold")
    svg.text(20, 52, "books.genre_id REFERENCES genres.id", size=13, color="#4b5563")
    rows = [
        ("1984", 3),
        ("The Hobbit", 2),
        ("Animal Farm", None),
        ("Unknown Book", 99),
    ]
    left = table(svg, 20, 100, "books", [("title", 200), ("genre_id", 90)], rows,
                 ["match", "match", "nomatch", "bad"], ["start", "end"])
    right = table(svg, 540, 100, "genres", [("id (primary key)", 130), ("name", 110)], GENRES,
                  align=["end", "start"])
    svg.curve(left[0][2], left[0][0], right[2][1], right[2][0])
    svg.curve(left[1][2], left[1][0], right[1][1], right[1][0])
    # rejected row
    y = left[3][0]
    svg.line(left[3][2], y, 400, y, color=BAD, dash="5,4")
    svg.add(f'<path d="M404,{y-7} L418,{y+7} M418,{y-7} L404,{y+7}" stroke="{BAD}" stroke-width="3"/>')
    ny = 100 + ROW_H * 5 + 30
    svg.text(20, ny, "Animal Farm: genre_id is NULL. This is allowed, the book simply has no genre yet.",
             size=13, color="#92400e")
    svg.text(20, ny + 22, "Unknown Book: there is no genre with id 99, so the database rejects the row.",
             size=13, color=BAD)
    svg.save("foreign-key.svg")


def many_to_many_diagram():
    svg = Svg(820, 300)
    svg.text(20, 30, "Many-to-many: a junction table in the middle", size=18, weight="bold")
    svg.text(20, 52, "Good Omens has two authors; George Orwell wrote two books", size=13, color="#4b5563")
    books = [(1, "1984"), (9, "Animal Farm"), (5, "Good Omens"), (4, "The Hobbit")]
    links = [(1, 1), (9, 1), (5, 5), (5, 6), (4, 4)]
    authors = [(1, "George Orwell"), (5, "Terry Pratchett"), (6, "Neil Gaiman"), (4, "J. R. R. Tolkien")]
    top = 100
    lb = table(svg, 20, top, "books", [("id", 40), ("title", 140)], books, align=["end", "start"])
    mid = table(svg, 300, top, "book_authors", [("book_id", 80), ("author_id", 80)], links,
                ["match"] * 5, ["end", "end"])
    ra = table(svg, 580, top, "authors", [("id", 40), ("name", 170)], authors, align=["end", "start"])
    bi = {b[0]: i for i, b in enumerate(books)}
    ai = {a[0]: i for i, a in enumerate(authors)}
    for k, (b, a) in enumerate(links):
        svg.curve(lb[bi[b]][2], lb[bi[b]][0], mid[k][1], mid[k][0])
        svg.curve(mid[k][2], mid[k][0], ra[ai[a]][1], ra[ai[a]][0])
    svg.save("many-to-many.svg")


if __name__ == "__main__":
    for kind in JOIN_INFO:
        join_diagram(kind)
    venn_cheatsheet()
    cross_diagram()
    self_join_diagram()
    count_trap_diagram()
    normalization_diagram()
    foreign_key_diagram()
    many_to_many_diagram()
