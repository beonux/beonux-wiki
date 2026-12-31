# Décidez des mises à jour sans risque

> Demandez quelle version est plus récente, laquelle garder et quand revenir en arrière.

This library answers seven questions with yes, no or an order. Your program finds out the facts and passes them in. The library reads no file and changes nothing.

When you do not know a fact, pass the value that leads to no. Each part below says which one that is.

## Add it to your program

The library is not on crates.io. Name an exact commit:

```toml
[dependencies]
beonux-decisions = { git = "https://github.com/beonux/beonux-decisions", rev = "<commit>" }
```

It needs Rust 1.85 or newer, and nothing else.

## Which version is newer

`version_rank` turns a version into one number. The newer version has the larger number. A finished release has no build number, so pass `u32::MAX` for it.

```rust
use beonux_decisions::version_rank;

let trial = version_rank(0, 0, 1, 51); // 0.0.1-dev.51
let release = version_rank(0, 0, 1, u32::MAX); // 0.0.1
assert!(trial < release);
```

Your program reads the text of the version. It has to refuse a build number of 4294967295, because that number stands for a release.

## Which system to go back to

A computer keeps two copies of the system. Ask `is_fallback` about each. It says yes to the newest good copy that is older than the running one. Pass `false` for a copy that is still on trial.

```rust
use beonux_decisions::{is_fallback, version_rank};

let old = version_rank(0, 0, 1, u32::MAX);
let running = version_rank(0, 0, 2, u32::MAX);
assert!(is_fallback(running, old, true, running, true));
```

If both answers are no, there is nothing to go back to.

## Whether to keep a new system

`has_passed_trial` says yes when no service has failed, and the login screen has been there for ten seconds. Pass `false` first if the list of services could not be read.

```rust
use beonux_decisions::has_passed_trial;

assert!(has_passed_trial(true, 0, true, 10));
assert!(!has_passed_trial(false, 0, true, 10));
```

## Whether to offer an update

`may_offer` says yes to a newer version, unless that version has failed on this computer before.

```rust
use beonux_decisions::{may_offer, version_rank};

let release = |patch| version_rank(0, 0, patch, u32::MAX);
assert!(!may_offer(release(1), release(2), true, release(2)));
assert!(may_offer(release(1), release(3), true, release(2)));
```

## Whether an image is the signed one

Check the signature with a program that was made for it, such as GnuPG. Then give `is_signed_image` the result, the number of images that fit, and both checksums. Each checksum is cut into two halves of 128 bits.

```rust
use beonux_decisions::is_signed_image;

let (listed, found) = ([7, 9], [7, 8]);
assert!(!is_signed_image(true, 1, listed[0], listed[1], found[0], found[1]));
```

## Whether a disk may be erased

`may_erase` says yes to a whole disk that is large enough, can be written and is not in use. If you do not know whether it is in use, pass `true`.

```rust
use beonux_decisions::may_erase;

let (size, needed) = (64_000_000_000, 32_212_254_720);
assert!(may_erase(true, false, false, size, needed));
assert!(!may_erase(true, false, true, size, needed));
```

Always ask the person as well. A yes only says that nothing speaks against it.

## Whether search may read a file

`may_read` says yes when the permissions are known and reading is on. The file also has to lie in the chosen folder, and no rule may keep it out. Follow every link before you decide where the file lies.

```rust
use beonux_decisions::may_read;

assert!(may_read(true, true, true, false));
assert!(!may_read(true, true, true, true));
```

## How far to trust the answers

The compiled code of all seven is checked against proofs. A proof covers what its text says, and nothing more. If your program passes a wrong fact, the answer is wrong as well. [How far to trust the proofs](https://github.com/beonux/beonux-decisions/blob/1585f06a36b1b5cfa31047670af48fc29c8a022b/docs/ASSURANCE.md) says what is covered.

Every example on this page runs in the tests.
