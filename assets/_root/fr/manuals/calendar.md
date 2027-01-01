# Calendrier

> Planifiez vos journées, répétez ce qui revient et gardez tout sur cet ordinateur.

Calendar shows what is on your days. Everything stays on this computer. It has no reminders in 0.0.1: the alarms of [Clock](https://github.com/beonux/beonux-clock) ring.

## Look around

Calendar opens with today: its hours at the left, and a small month at the right. A line under a number says that something is on that day. Press a day to see it. In a narrow window the day stands below the month, as a list.

Ctrl and 1 shows a day, Ctrl and 2 a week, and Ctrl and 3 a month. The week and the month have the whole window, and a press on a day in them opens that day. Page Up and Page Down go back and forward, and Ctrl and T comes back to today.

A day begins at seven in the morning. Scroll up for the hours before.

## Write an event

Press **New Event**, press a free half hour in a day or a week, press a day of the small month twice, or press Ctrl and N. Write what it is, and press Done.

- **A time** can be typed: `9`, `930`, `9:30`, `21h15` or `9.30 pm`. The two buttons beside it move it by a quarter of an hour.
- **The end** moves with the beginning, so the event stays as long as it was.
- **All day** is for whole days, such as a trip.
- **Repeat** is for each day, week, second week or year, or for each month on the date or on the weekday. It can have a last day.

## Change or delete one

Press the event. For one that repeats you choose: all of them, or only this one.

Nothing asks whether you are sure. **Undo**, or Ctrl and Z, takes the last change back.

## Search

Ctrl and F looks in titles, places and notes. What comes next stands first.

## Calendar files

Open a file that ends in `.ics`, such as an invitation in a mail. Calendar says how many events it has, and adds them only when you press Add Them.

Ctrl and S saves a copy of all your events as such a file. Other calendars can read it.

## Keys

| Key | What it does |
| :--- | :--- |
| Ctrl+N | New event |
| Ctrl+T | Today |
| Page Up, Page Down | Back, forward |
| Ctrl+1, Ctrl+2, Ctrl+3 | Day, week, month |
| Ctrl+F | Search |
| Ctrl+Z | Take the last change back |
| Ctrl+O | Open a calendar file |
| Ctrl+S | Save a copy |
| Escape | Leave the fields or the search |
| Ctrl+W, Ctrl+Q | Close the window |

## Where your events are

In `~/.local/share/beonux-calendar/calendar.ics`. Only you can read it. Copy this file to keep your events, and put it back at the same place to have them again. An open window sees the change by itself.

If the file is damaged, Calendar keeps it as `calendar-damaged.ics` beside a new one, and says so.

A file may have 32 MB and 50,000 events. An event that repeats is shown at most 1,000 times.

## In a terminal

`beonux-calendar list 2026-12-30 2027-01-02` writes the events of these days as one line of JSON, and opens no window. Without the second day it is one day, and without both it is today.
