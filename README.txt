==============================================================
  COMPUTER LAB INVENTORY AND LOAN SYSTEM  -  USER MANUAL
==============================================================


1. WHAT IS THIS PROGRAM?
--------------------------------------------------------------
This program helps to keep track of the equipment in a school
computer lab. With it you can:

  - make categories (for example Laptop, Mouse, Monitor)
  - add and remove devices inside each category
  - give every device its own label (L1, L2, M1 ...)
  - loan a device to a student and write down who has it
  - return a device and see if it came back late
  - see which devices are on loan, which are overdue, and the
    history of all the loans

Everything you do is saved automatically, so the information
is still there the next time you open the program.


2. WHAT YOU NEED
--------------------------------------------------------------
  Python 3.7 or newer.

Check if you already have it:
  Windows:       open Command Prompt, type  python --version
  Mac / Linux:   open Terminal, type  python3 --version

If you see a version number like  Python 3.13  you are ready.

How to install Python if you do not have it:
  Windows: go to www.python.org, download Python, and run it.
           IMPORTANT: tick "Add python.exe to PATH" on the first
           screen, then click Install.
  Mac:     go to www.python.org, download the macOS installer,
           and open it. (IDLE is included.)
  Linux:   Python is usually already there. If not, in Terminal:
               sudo apt install python3 idle3
           (This is for Ubuntu and Debian. On other systems use
           your package manager.)



3. THE FILES
--------------------------------------------------------------
Keep these 3 files together in ONE folder:

  main.py            RUN THIS ONE. It has the menu.
  inventory_base.py  the code for categories and devices
  loan_base.py       the code for loans and borrowers

Only run main.py. The other two just hold code that main.py
uses, so running them alone does nothing.


4. HOW TO START THE PROGRAM
--------------------------------------------------------------
WAY A - VS CODE  (Windows, Mac and Linux)
  1. Install VS Code and its "Python" extension (VS Code offers
     it when you open a .py file).
  2. Click File > Open Folder and choose the folder with the
     3 files. (Open the FOLDER, not just one file. This makes
     the data files get saved in the right place.)
  3. Click main.py in the list on the left.
  4. Click the triangle  >  at the top right (Run Python File),
     or press  Ctrl + F5.
  5. A terminal opens at the bottom with the menu.
     CLICK INSIDE THE TERMINAL, type a number, press Enter.
  6. If VS Code asks you to choose a Python interpreter, pick
     the newest Python 3 in the list.

WAY B - IDLE  (comes with Python)
  1. Open IDLE:
       Windows: Start menu, type  IDLE
       Mac:     Spotlight (Cmd + Space), type  IDLE
       Linux:   open Terminal and type  idle3
  2. Click File > Open and choose main.py.
  3. In the main.py window press  F5  (or Run > Run Module).
     On some Macs and laptops use  fn + F5.
  4. The menu shows in the window called "IDLE Shell". Click at
     the bottom of that window, type a number, press Enter.
  Note: the 3 files must be in the same folder.

WAY C - TERMINAL / COMMAND PROMPT
  Windows:
    1. Open the folder with the files.
    2. Click the address bar, type  cmd  and press Enter.
    3. Type:   python main.py     (or  py main.py )
  Mac:
    1. Open Terminal (Spotlight, type Terminal).
    2. Type  cd  then a space, drag the folder into the
       Terminal window, and press Enter.
    3. Type:   python3 main.py
  Linux:
    1. Right-click inside the folder and choose "Open in
       Terminal" (or use the cd command).
    2. Type:   python3 main.py


The menu will appear:

  --- Computer Lab Inventory and Loans ---
  1. View inventory
  2. Add category
  3. Remove category
  4. Add device
  5. Remove device
  6. Loan a device
  7. Return a device
  8. View current loans
  9. View overdue loans
  10. View loan history
  0. Exit
  Choose an option:

Type the number of the option and press Enter.


5. HOW TO USE EACH OPTION
--------------------------------------------------------------

OPTION 1 - View inventory
  Shows every category with the number of devices in it. Under
  each category you see every device like this:

     L1 - Dell XPS - available
     L2 - HP - ON LOAN to Alice (S001), due 2026-12-12

OPTION 2 - Add category
  Type the name of the new category, for example  Laptop
  - It is not case sensitive: "laptop" and "Laptop" are the
    same category.
  - The first letter is made a capital letter automatically.
  - You cannot add the same category twice.

OPTION 3 - Remove category
  Type the name of the category to remove.
  - If the category has devices, the program asks if you are
    sure. Type  y  to remove the category AND all its devices.
    Type anything else to cancel.
  - A category cannot be removed if one of its devices is on
    loan. Return the device first.

OPTION 4 - Add device
  1. Type the category name (the existing categories are shown
     to help you).
  2. Type a description, for example the brand or model. You
     can leave this empty by pressing Enter.
  The program gives the device its label by itself and shows
  it to you.

OPTION 5 - Remove device
  1. Type the category name.
  2. Type the label of the device, for example  L1
     (small letters like  l1  also work).
  - A device that is on loan cannot be removed. Return it
    first.

OPTION 6 - Loan a device
  1. Type the label of the device, for example  L1
  2. Type the name of the borrower.
  3. Type the student ID of the borrower.
  4. Type how many days the loan is for. Press Enter without
     typing anything to use the normal 7 days.
  The program shows the date the device must be back.
  - Name and student ID cannot be empty.
  - The days must be a whole number of 1 or more.
  - A device that is already loaned cannot be loaned again.

OPTION 7 - Return a device
  Type the label of the device that is coming back. If it was
  returned after the due date, the program tells you how many
  days late it was.

OPTION 8 - View current loans
  Shows all the devices that are out right now, who has them,
  the date they went out and the due date. Late ones are marked
  with  ** OVERDUE by N day(s) **

OPTION 9 - View overdue loans
  Shows only the loans that are late (not returned and past the
  due date).

OPTION 10 - View loan history
  Shows every loan ever made, newest first, with the return date
  or NOT RETURNED.

OPTION 0 - Exit
  Closes the program. Your data is already saved.


6. HOW THE LABELS WORK
--------------------------------------------------------------
Every device label is the FIRST LETTER of its category followed
by a number, in the order the devices were added:

  1st laptop = L1      2nd laptop = L2      3rd laptop = L3

Things to know:
  - A label is never used twice. If you remove L2, the next
    laptop is L3, not L2 again. This keeps the loan history
    correct.
  - If two categories start with the same letter (for example
    Mouse and Monitor), they share the same numbers so that the
    labels stay different:  M1 (mouse), M2 (monitor), M3 ...


7. EXAMPLE
--------------------------------------------------------------
Adding a laptop and loaning it (what you type is after the
colon):

  Choose an option: 2
  New category name (example: Laptop): Laptop
  Category Laptop added.

  Choose an option: 4
  Category name: Laptop
  Description (brand/model, can be empty): Dell XPS
  Device added. Its label is L1.

  Choose an option: 6
  Label of the device to loan (example: L1): L1
  Borrower name: Alice
  Student ID: S001
  How many days? (press Enter for 7):
  L1 loaned to Alice (S001). Due back on 2026-12-12.

  Choose an option: 7
  Label of the device being returned (example: L1): L1
  L1 returned by Alice (S001).


8. MESSAGES YOU MAY SEE
--------------------------------------------------------------
  "That category does not exist."
      The category name was typed wrong, or not added yet.

  "That category already exists."
      You tried to add a category that is already there.

  "There is no device with the label X."
      The label does not exist. Check it with option 1.

  "X is already loaned to NAME."
      The device is out. Return it first (option 7).

  "X is on loan so it cannot be removed."
  "Cannot remove it, X is still on loan."
      Return the device first, then remove it.

  "X is not on loan."
      You tried to return a device that is already back.

  "Please type a number of days."
      The loan period must be a whole number, like 7.

  "Invalid option, try again."
      The menu choice was not one of the numbers shown.


9. YOUR DATA
--------------------------------------------------------------
  - The data is saved after every action in the 3 .csv files.
  - Back up: copy the 3 .csv files to another place.
  - Move to another computer: copy the 3 .py files AND the
    3 .csv files to the same folder on the new computer.
  - Start again from nothing: close the program and delete the
    3 .csv files. WARNING: this deletes all your data.
  - The .csv files can be opened in Excel to look at them. Do
    not change the first line (the column names). It is safer
    to use the program to make changes.


10. GOOD TO KNOW
--------------------------------------------------------------
  - One person uses the program at a time. If two people open
    it together, the one that saves last will overwrite the
    other.
  - There is no password.
  - Always use option 0 to close the program, and wait for it
    to say "Goodbye!".
  - If the program says  python is not recognized  on Windows,
    Python is not installed or not added to the PATH. Install
    it again from www.python.org and tick "Add Python to PATH".

==============================================================
