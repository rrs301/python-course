## Chapter 16

1. Read the finished organizer in the 16-claude-code folder. Before we change anything, explain in simple words what it does and how to run it from this project folder.

2. In the organizer in 16-claude-code, I want sound files like mp3 and wav to go into their own Audio folder. Add a few to the sample downloads so I can try it.

3. Now save a text report after each tidy-up showing where every file went. Keep it outside Downloads so it is never sorted. A cancelled run, or one with nothing to move, writes none.

## Chapter 17

1. I want my expense tracker in projects/2-expense-tracker/ai-version to keep its data, record dates and show monthly totals. Read it and show me a short plan in simple words. Don't change anything yet.

2. Now do the first part. Save my expenses in a JSON file next to the program, so they are still there when I start it again.

3. Add a date to each expense: I type YYYY-MM-DD or press Enter for today, and a wrong date is asked again. Add a monthly summary, and keep my older saved expenses working.

4. The program is getting long. Split it into a few small modules a beginner can follow, keep tracker.py as the file I run, and don't change how it behaves.

5. Explain the function that adds an expense, and the functions it calls, line by line, for a beginner. Then trace what I type from the keyboard into the saved file. Don't change any code.

6. I chose to see the total and got the error below. Explain in simple words what caused it, then fix it.

7. In the monthly summary, show the newest month first. Under each month, also show its full total and the category where I spent the most.

## Chapter 20

1. Build a web page for this job finder. The user uploads a resume as a PDF, types a job title and clicks Find jobs. Our Python server should show it at http://localhost:8000, with nothing new to install.

2. Show the saved jobs as cards, best score first, with the company, matching and missing skills, the advice and a link to the job. Use a dark look with one yellow accent.

3. A search takes about 15 seconds. While it runs, show that on the page and stop double clicks. If it fails, show our server's message in a clear way and keep what the user typed.

4. Let the user mark a job as applied, and take the mark away again. It must still be there after a page reload. A new search that finds the same job again must keep the mark.

5. Explain what happens when I mark a job as applied, from the click to the database row. Show me the file and function at each step. Don't change any code.

6. Let the user delete a saved job. Ask to confirm on the page, not in a browser popup.

7. Add a button that downloads all saved jobs as a CSV file that opens in Excel or Google Sheets, with a clear file name.