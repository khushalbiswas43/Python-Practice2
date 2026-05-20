def run_quiz():
  questions = [
    {
      'question': 'What is the capital of France?',
      'options': ['A) Berlin', 'B) Madrid', 'C) Paris', 'D) Rome'],
      'answer': 'C'
    },
    {
      'question': 'What is the largest planet in our solar system?',
      'options': ['A) Earth', 'B) Jupiter', 'C) Mars', 'D) Saturn'],
      'answer': 'B'
    },
    {
      'question': 'Who wrote "To Kill a Mockingbird"?',
      'options': ['A) Harper Lee', 'B) Mark Twain', 'C) Ernest Hemingway', 'D) F. Scott Fitzgerald'],
      'answer': 'A'
    }
  ]

  score = 0

  ''' enumerate() function is used to loop through the questions list, providing both the index (i) and the question (q) for each iteration. This allows us to display the question number (Q1, Q2, etc.) along with the question text. '''

  for i, q in enumerate(questions):
    print(f"Q{i + 1}: {q['question']}")
    for option in q['options']:
      print(option)
    user_answer = input("Your answer (A/B/C/D): ").upper()
    if user_answer == q['answer']:
      score += 1
  print(f"Your final score is: {score}/{len(questions)}")
run_quiz()