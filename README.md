# learner-sucess-desk
# project overview
an offline desktop application to manage learners registration,calculate their quiz results ,learners status,store recored in SQLite and provide a learning-break number-guessing challenge.
# project flow
input
|
valid learners information 
|
calculate results and fees 
|
stores learners in SQLite database
|
display records in GUI
|
generate reports 
|
play number guessing game 
# business rules and expected behaviour 
-quiz mark must be between 0 to 100
-pass = mark >= 60
-at risk = mark < 60 
-standard fee = 500
-funded fee = 250 
-follow-up date = registration date plus 14 days 
# forsseeable errors 
-a non-numeric mark (invalid quiz mark)
-a duplicated learner ID (SQLite refuses it and the app show a message )
-a missing or locked file(the app shows a file or database message)
-invalid registration date 
# test results 
L104 rejected(not-a-mark)-invalid quiz mark
GUI database change(updated learner record saved)
game results(display win or loss)

# git log
git init 
git add .
git commit -m ""