# Horloge

> Suivez l’heure d’autres villes, réglez vos alarmes et chronométrez tout.

Clock has four pages: World, Alarms, Stopwatch and Timers. Everything stays on your computer.

## World

Type the name of a city and press Enter, or choose one of those that are offered. For each city you see its time, and how far it is ahead or behind. You also see when the sun rises and sets. Press a city to find Remove.

Only cities that have a time zone of their own are known. For another one, take a large city nearby.

## Alarms

Press the plus. Two wheels show the hour and the minute. Turn them with a finger, the wheel of a mouse or the arrow keys. You can also press a number that you see.

Below them you can give a name, a sound and the days on which it repeats. Without a day it rings once. The tick sets the alarm and the cross leaves everything as it was.

It is faster with the keyboard: type `730` and press Enter. When a wheel has all its digits, the next one takes over.

The next alarm is at the top, with the time until it rings. Press an alarm to change or remove it. Its switch turns it off and keeps it.

When it rings, Escape stops it. Almost any other key gives you 9 minutes more. So a sleepy hand cannot turn it off by mistake.

- **The window may be closed.** The alarm still rings, as long as you are signed in.
- **After a restart** alarms ring once you have signed in.
- **A sleeping computer is not woken.** The page says so below your alarms. An alarm that is more than 15 minutes late does not ring. Clock says that it was missed.
- **When clocks are changed,** an alarm in the hour that comes twice rings the first time. One in the hour that is left out rings as much later as the clocks go forward.

## Timers

Turn the wheels to the hours, minutes and seconds, and press the round start button. A name and a sound are up to you. The digits that you type go to the minutes first, and then to the seconds. The cross puts the wheels back to five minutes.

Several timers run at once, each for up to 24 hours. They are at the top, with a ring that shows how much is left. The button in the ring lets one stand still, and go on. Press its line to let it run a minute longer or to end it.

A sleeping computer is not woken for a timer either. The timer rings as soon as the computer wakes, however late it is.

Below the wheels are the last eight timers that you started. Their round button starts one again, with the same name and sound. Press a line to find Remove.

## Stopwatch

Start it, take a lap, stop it, and set it back to zero. It goes on while the window is closed. With two laps or more you see which was the fastest and which the slowest. There is room for 999 laps.

## Keys

| Key | What it does |
| :--- | :--- |
| Ctrl+1 to Ctrl+4 | Go to a page |
| Ctrl+N | The wheels for a new alarm |
| Ctrl+T | The wheels for a new timer |
| A letter | Begins to look for a city, on World |
| A digit | Turns the wheels, on Alarms and Timers |
| Up, Down | Turn a wheel by one |
| Enter | Sets the alarm or starts the timer, on a wheel or in the name |
| Escape | Leaves the wheels, on Alarms |
| Space, L | Start or stop, and take a lap, on Stopwatch |
| Ctrl+W, Ctrl+Q | Close the window |

`beonux-clock-window --page=alarms` opens the window at a page: `world`, `alarms`, `timers` or `stopwatch`.

## The command

`beonux-clock` says what the clock knows, for a bar or another program.

| Call | What it does |
| :--- | :--- |
| `beonux-clock status --json` | Writes everything as one line of JSON |
| `beonux-clock status --follow` | Writes that line, and again after each change, until nobody reads any more |
| `beonux-clock plan` | Asks systemd to ring at the next alarm or timer. The window does it after each change; you need it after you have changed the file yourself |
| `beonux-clock --version`, `-V` | Writes the version |
| `beonux-clock --help`, `-h` | Writes a short help |

It ends with a number:

- 0: all is right
- 1: it cannot read a file, or systemd does not keep the plan
- 2: the call is wrong

## The JSON

| Name | What it is |
| :--- | :--- |
| `version` | 1. It goes up when a program that reads the line must change |
| `now` | This moment, in seconds since 1970 |
| `next_alarm` | `null`, or the alarm that rings next: its `id`, `name`, the moment `at` in seconds since 1970, and the `time` of the day |
| `timers` | Each timer: `id`, `name`, `state` (`runs`, `paused` or `over`), `length_ms`, `end_ms` while it runs and `left_ms` while it stands still |
| `stopwatch` | `since_ms`, when it was started, or `null`; and `before_ms`, what it had counted before that |
| `cities` | Each city: `zone`, `city`, `country`, `offset` in seconds from UTC, `offset_until`, when that changes, `time`, `day` (1 is tomorrow, -1 is yesterday), `sunrise`, `sunset` and `is_day` |

A program can count down by itself from `end_ms`, so `--follow` writes nothing while only time goes on.

## The file

`~/.local/state/beonux-clock/clock.txt` has one thing in each line. You can change it with an editor. A line that is not understood is left out.

```text
city Asia/Tokyo
alarm 1 450 31 on - bell Get up
timer 2 600000 paused 420000 chimes Tea
recent 600 chimes Tea
```

| Line | What follows |
| :--- | :--- |
| `city` | The name of a time zone, as in `/usr/share/zoneinfo` |
| `alarm` | Number, minutes after midnight, days, `on` or `off`, when it rings again or `-`, sound, name. The days are a sum: Monday 1, Tuesday 2, Wednesday 4, Thursday 8, Friday 16, Saturday 32, Sunday 64. 0 rings once |
| `timer` | Number, length, `runs` with its end or `paused` with what is left, sound, name. The lengths in milliseconds |
| `recent` | A timer that was started before: its length in seconds, sound, name. The last 8 are kept |
| `watch` | What the stopwatch had counted, and when it was started. Each `round` after it is a mark |

There is room for 99 alarms, 99 timers and 99 cities. A name has at most 60 letters. The sounds are `bell`, `chimes`, `wood` and `pulse`; another name rings the bell.

## Settings

`TZ=Asia/Tokyo` lets the program take another zone for that of the computer. `TZDIR` names another folder of time zones, and `XDG_STATE_HOME` another place for the file.
