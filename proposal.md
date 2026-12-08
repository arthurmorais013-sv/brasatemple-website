# Proposal

## What will (likely) be the title of your project?

BRASA TEMPLE WEBSITE

## In just a sentence or two, summarize your project. (E.g., "A website that lets you buy and sell stocks.")

A website for the Brazilian club at Temple that shows the club's upcoming events, the members of the e-board, and lets new members sign up online. I built it using Python (Flask), HTML, CSS and a little JavaScript.

## In a paragraph or more, detail your project. What will your software do? What features will it have? How will it be executed?

BRASA Temple is a Flask web application that works as the club's home page. Users can read about the club, check the upcoming events, and filter the events by type (parties, games, food). The website also shows the e-board members with their photos and roles, and there are two icons at the bottom so people can follow the club on Instagram and WhatsApp. The event and member information is stored in Python data structures. When someone submits the sign-up form, the Flask backend validates the name and e-mail and saves them to a CSV file that only I can access. The JavaScript part handles the event filter buttons in the browser. The page is styled with custom CSS (colors, typography, card layout, responsive grid). The project is executed by running "python brasaApp.py", which starts the Flask server, and opening the site in a browser. The code is hosted on GitHub with a README that explains how to install the dependencies and run the project.

## If planning to combine 1051's final project with another course's final project, with which other course? And which aspect(s) of your proposed project would relate to 1051, and which aspect(s) would relate to the other course?

Not applicable.

## If planning to collaborate with 1 or 2 classmates for the final project, list their names, email addresses, and the names of their assigned TAs below.

Not applicable. I worked on this project by myself.

## In the world of software, most everything takes longer to implement than you expect. And so it's not uncommon to accomplish less in a fixed amount of time than you hope.

### In a sentence (or list of features), define a GOOD outcome for your final project. I.e., what WILL you accomplish no matter what?

A working Flask website with an events section, an e-board section, an "About us" section and a sign-up form that saves new members to a CSV file, with a README that explains how to run it locally.

### In a sentence (or list of features), define a BETTER outcome for your final project. I.e., what do you THINK you can accomplish before the final project's deadline?

- Event filtering by type (parties, games, food) with JavaScript
- E-board member photos, loaded from the member data in Python
- Instagram and WhatsApp links
- Custom styling with CSS (colors, fonts, cards and a responsive grid)

### In a sentence (or list of features), define a BEST outcome for your final project. I.e., what do you HOPE to accomplish before the final project's deadline?

Things I could work on in the future that were not completed: storing events, members and sign-ups in a SQLite database instead of Python lists and a CSV file; a separate page for each event; and deploying the site publicly.

## In a paragraph or more, outline your next steps. What new skills will you need to acquire? What topics will you need to research? If working with one of two classmates, who will do what?

I worked on this project by myself. If I continue working on it for the club, my next step is to learn SQLite with Python, to replace the CSV file and the Python lists with a database. I would also learn how to deploy a Flask app on a free hosting service and how to keep private data, such as sign-up e-mails, out of the public GitHub repository.