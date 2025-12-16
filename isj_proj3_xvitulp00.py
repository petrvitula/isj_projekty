#!/usr/bin/env python3

# ukol za 2 body
def halves_of_even_double_of_odd(numbers: list[int]) -> list[int]:
    """Re-arranges and re-calculates the given list of integers so that
       halves of even numbers will go first, followed by doubles of odd ones

    >>> halves_of_even_double_of_odd([2,4,2,5,6])
    [1, 2, 1, 3, 10]
    >>> halves_of_even_double_of_odd([3,2,0,5,4])
    [1, 0, 2, 6, 10]
    >>> halves_of_even_double_of_odd([2])
    [1]
    >>> halves_of_even_double_of_odd([])
    []
    >>> halves_of_even_double_of_odd([3])
    [6]
    """
    even_numbers = [n // 2 for n in numbers if n % 2 == 0]
    odd_numbers = [n * 2 for n in numbers if n % 2 != 0]
    return even_numbers + odd_numbers

# ukol za 3 body
def multichoice_scoring(answers: list[int],
                        scoring: list[tuple[int, float, float]]
                        ) -> float:
    """Scores and return the answers to a multi-choice test
       (with exactly one correct answer per question).
       The choices selected by a participant are listed in answers, 
       if there were 3 questions and the participant selected the 1st option 
       for the 1st question, did not answer the second, and took the 2nd option
       for the 3rd question, the input shall correspond to [0, None, 1]
       Parameter scoring corresponds to the list of triples consisting of:
       - identification (index) of the right answer;
       - number of points for the right answer to the question;
       - negative number of points to be counted, if the answer is incorrect.
       Zero points should be given for non-answered questions.
       The answers and scoring lists should have the same length
       (does not need to be tested) and share the ordering of the questions.

    >>> multichoice_scoring([], [])
    0
    >>> multichoice_scoring([3, 4, None, 0], [(2, 3.5, -1.5), (4, 3, -1.5), (2, 2, -1), (0, 2, -1)])
    3.5
    """
    total_score = 0.0
    
    for answer, score_tuple in zip(answers, scoring):
        correct_answer, points_right, points_wrong = score_tuple
        
        if answer is None:
            continue
        elif answer == correct_answer:
            total_score += points_right
        else:
            total_score += points_wrong
            
    return 0 if total_score == 0.0 else total_score

if __name__ == "__main__":
    import doctest
    doctest.testmod()
