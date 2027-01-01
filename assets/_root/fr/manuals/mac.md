# App Mac

> Placez Beonux à côté de macOS. En préparation.

One app will put Beonux beside macOS, with everything in macOS still there. **It is not ready: there is nothing to open yet.** Until then a USB stick does it; [Beonux on a Mac](https://github.com/beonux/beonux-core/blob/main/docs/MAC.md) shows how.

## Is my Mac one of them?

Click the Apple menu, then **About This Mac**.

| It says | What that means |
| :--- | :--- |
| Processor: Intel, and the Mac has Apple's T2 chip | Beonux can start on it |
| Chip: Apple M1 or later | Beonux cannot start on it yet |
| Processor: Intel, without that chip | This app is not for it. A USB stick may work |

To see whether it has the T2 chip, hold Option, open the Apple menu and choose **System Information**. Select **Controller** or **iBridge**.

Most Intel Macs from 2018 to 2020 have it, and so has the iMac Pro. The iMac of 2019 does not. Apple has [the whole list](https://support.apple.com/en-us/103265).

You need macOS 13 or later. You also need free space: 30 GB for macOS and at least 32 GB for Beonux.

## Before you begin

Copy what you cannot lose to another disk, with Time Machine for example. The app makes no copy, and no program that changes a disk can promise that nothing goes wrong.

## What will happen

1. **Open the app.** It says how much space Beonux takes, and what remains for macOS. You choose nothing.
2. **Allow it once**, with the password of your Mac. Before this, nothing on the disk has changed.
3. **Carry on with your work** while it fetches Beonux and checks who signed it. You may close the lid; it goes on afterwards.
4. **Allow another system.** This one step is Apple's, and only you can do it. The app shows it large. Take a picture with your phone, because the Mac restarts into a screen without the app.
5. **Beonux starts.**

Step 4 lowers a protection of the Mac: from then on it starts systems that Apple did not sign. The app says so, and how to turn it on again.

## Go back to macOS

Open the app in macOS and choose **Remove Beonux**. macOS gets all of its space back. **What you saved in Beonux is erased**, so copy it first.

## When it stops

| It says | Do this |
| :--- | :--- |
| Beonux needs a Mac with an Intel processor | Nothing on the disk was changed. Use another Mac |
| How many GB to free | Empty the Trash, or move large files away. It goes on by itself |
| Plug it in | Connect the charger. It goes on by itself |
| It waits for the internet | Nothing. It goes on when the Mac is online |

macOS is slow to give space back at times. The app asks once more by itself, and says so if the space did not come back.

## What works today

The [README](https://github.com/beonux/beonux-mac/blob/57f08b96807226c25c98163085c7cddfea2cc8b2/README.md#capabilities-at-a-glance) says it for each part. If you build software, `make check` tries all of it on a disk that is only a file.

## Help

Ask in the [discussions](https://github.com/orgs/beonux/discussions), or tell us what went wrong in an [issue](https://github.com/beonux/beonux-mac/issues).
