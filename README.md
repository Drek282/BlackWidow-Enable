This Python 3 script is a version of an older Python 2 blackwidow_enable.py that supports the Razer BlackWidow V4 X.  I use this on my own personal system which at this time is running Debian 13 with a full Wayland KDE desktop. It "works for me" but use this at your own risk.  This script is provided as is, with no guarantees of any kind, to the extent allowed by law.

## **Who this is for**

Anyone who runs Linux and doesn't want to use OpenRazer for some reason, or can't get the DKMS driver to compile successfully.

Using this script gives access to the M keys.  When the script works as intended, the M keys register as F13–F18.  They can then be bound to commands and scripts in the desktop, like any other key.

## **Prerequisites**

You will need to install Python 3 USB support.  On Debian and Ubuntu you can run the following command:

`sudo apt install python3-usb`

If the keyboard has been used with Synapse, a factory reset may be necessary.  Unplug the keyboard, hold down `esc`, `caps` and the space bar, then plug it back in while continuing to hold the keys.  Wait for the lighting to stabilize, which shouldn't take more than a few seconds, then let go of the keys.

If the reset is interrupted before the lighting stabilizes, the keyboard may become temporarily unresponsive. Repeat the reset procedure and let it complete.  In my testing, this restored normal function.  Be aware that a reset of this kind carries some risk.

## **Usage**

The script must be run with root privileges:

`sudo python3 blackwidow_enable.py`

It will need to be rerun after every login to the desktop, or after the keyboard is unplugged.

***Important notes on security for the following suggestion.***

NOPASSWD rules allow scripts to run as root without a password. If your account can edit or replace the script—or any directory along its path—you could accidentally grant root access to modified code. Put the script in a root-owned location that your regular account cannot write to, and keep the sudoers rule restricted to the exact Python executable and script path. Avoid paths with spaces in this rule. Only use visudo to edit sudoers rules.  Saving a file with visudo will validate it.

You can add the command to startup commands in your desktop.  You will have to use full paths in the command.  The command will be as follows:

`/usr/bin/sudo`

Then you can add the following as the command line arguments.

`-n /usr/bin/python3 /path-to-script-folder/blackwidow_enable.py`

Then you will need to give permission for that command to be run without having to enter a password.  This works on Debian 13:

`sudo visudo -f /etc/sudoers.d/blackwidow-enable`

Then add the following:

`username ALL=(root) NOPASSWD: /usr/bin/python3 /path-to-script-folder/blackwidow_enable.py`

Substitute "username" with your user account name.

## **Notes**

If you want to create a script, or system of scripts, that load application configurations for you, as I have, I would suggest creating a folder containing all M key scripts.  You could give them a name that contains a distinct app id that can be used in a script.  Then you can hard link them to the scripts that are bound, in the desktop configuration to the M keys.  Note that hard links only work if the source and destination are located on the same filesystem.

If you want to bind Unicode characters to the keys, the following command works for that purpose.  This method works under Wayland.  You will need to install ydotool (`sudo apt install ydotool` on Debian 13) to do this:

`wl-copy '°' && ydotool key 42:1 110:1 110:0 42:0`

This will allow you to use M keys as you would any other key, with the exception that in this use case the key does not repeat when held down.  Pressing the M key will produce a single character with no key continuation.  That means it would be unsuitable for, for example, controlling movement in a game.

While this script specifically supports the Razer BlackWidow V4 X, you could probably modify it to support other versions of the Razer BlackWidow keyboard by modifying the following line in the script:

`USB_PRODUCT = 0x0293`

The product ID is one value you would need to change, which you can find by running `lsusb`.  There may be other changes necessary, but in my case that was the only change necessary to support differing BlackWidow keyboard versions.

The line you are looking for would look something like this:

`Bus 003 Device 003: ID 1532:0293 Razer USA, Ltd Razer BlackWidow V4 X`

The product ID code would match the location and format of `0293`.

One last note about key codes.  The easiest way to find the key code for a specific key is to install evtest:

`sudo apt install evtest`

Then run the following command:

`sudo evtest /dev/input/eventN`

To find the correct event device run the following command:

`ls -l /dev/input/by-id/`

Look for a line like this for the Razer BlackWidow V4 X keyboard:

`lrwxrwxrwx 1 root root  9 Dec 19 21:25 usb-Razer_Razer_BlackWidow_V4_X-event-kbd -> ../event6`

The symlink target shows the event device (for example, event6). Replace N in the command below with that number.  The resulting command would look like this:

`sudo evtest /dev/input/event6`

Press a key and the resulting output will provide the key code number to use in the ydotool command.

## **License and Credits**

I have not been able to trace the complete history of this script or find a license for earlier versions. I have substantially modified it with AI assistance. No license is included with this repository. The following people are credited in earlier versions I found; I have not been able to determine which portions they contributed to this version:

- tuxmark5
- Michael Fincham
- Sergey
- Chen Levy
- Keith Petro
- Jesus Alkorta
- Roman Moiseev

Other people may also have worked on earlier versions; I do not know their names. GPT-6 Luna assisted with the Python 2-to-3 conversion, advice in the Usage and Notes sections, proofreading, and preparation for publication.