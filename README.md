This is a Python 3 version of blackwidow_enable.py that supports the Razer BlackWidow V4 X.  I use this on my own personal system which at this time is running Debian 13 with a full Wayland KDE desktop. It "works for me" but to the extent allowed by law use this at your own risk.  This script is provided as is, with no guarantees of any kind, again to the extent allowed by law.

## **Who This is For**

Anyone who runs Linux and doesn't want to use OpenRazer for some reason, or can't get the DKMS driver to compile successfully.

Using this script gives access to the M keys.  If it works properly they will register as F13 - F18.  They can then be bound to commands and scripts in the desktop, like any other key.

## **Prerequisites**

You will need to install the python3 usb support.  On Debian and Ubuntu you can run the following command:

`sudo apt install python3-usb`

If the keyboard is used or you know it has been previously configured with Synapse, you may need to perform a factory reset on the keyboard.  You can accomplish this on the Razer BlackWidow V4 X by unplugging the keyboard, holding down `esc`, `caps` and the space bar, then plug it back in.  Wait for the lighting to stabilize, which shouldn't take more than a few seconds, then let go of the keys.

If the reset is interrupted before the lighting stabilizes, the keyboard may become temporarily unresponsive. Repeat the reset procedure and let it complete; in my testing, this restored normal function.  But be aware that any reset of this kind does come with some inherent risk.

## **Usage**

The script must be run with root privileges:

`sudo python3 blackwidow_enable.py`

It will need to be rerun after every login to the desktop, or after the keyboard is unplugged.

***Important notes on security for the following suggestion.***

NOPASSWD rules allow scripts to run as root without a password. If your account can edit or replace the script—or any directory along its path—you could accidentally grant root access to modified code. Put the script in a root-owned location that your regular account cannot write to, and keep the sudoers rule restricted to the exact Python executable and script path. Avoid paths with spaces in this rule. After editing, validate the file with visudo before relying on it.

You can add the command to startup commands in your desktop, however, if you do that you will have to use full paths in the command.  The command will be as follows:

`/usr/bin/sudo`

Then you can add the following as the command line arguments.

`-n /usr/bin/python3 /path/blackwidow_enable.py`

Then you will need to give permission for that command to be run without having to enter a password.  This works on Debian 13:

`sudo visudo -f /etc/sudoers.d/blackwidow-enable`

Then add the following:

`[username—no brackets] ALL=(root) NOPASSWD: /usr/bin/python3 /path/blackwidow_enable.py`

## **Notes**

If you want to create a system for configurations that load with a system that loads apps for you, what I do is have a folder containing all my M key scripts.  They are given a name that contains a distinct app id that can be used in a script system, then I hard link them to the scripts that I have bound to the keys.

If you want to bind unicode characters to the keys, the following command works for that purpose.  The key point is that this works with wayland.  You will need to install ydotool to do this:

`wl-copy '°' && ydotool key 42:1 110:1 110:0 42:0`

While this script specifically supports the Razer BlackWidow V4 X, you could probably modify it to support other versions of the Razer BlackWidow keyboard by modifying the following line in the script:

`USB_PRODUCT = 0x0293`

All you would need is the product code, which you can find by running the following command:

`lsusb`

The line you are looking for would look something like this:

`Bus 003 Device 003: ID 1532:0293 Razer USA, Ltd Razer BlackWidow V4 X`

The product ID code would match the location and format of `0293`.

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