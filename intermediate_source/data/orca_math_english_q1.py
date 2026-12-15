
grammar_rules = """ S -> S_WHEN | S_REL | S_GERUND | S_PARTICIPLE | S_PROPERTY

# 1. Subordinate clause ("When the number A is divided by 9, ...")
S_WHEN -> 'When' DIVIDEND 'is' 'divided' 'by' DIVISOR ',' QR_CLAUSE '.'

# 2. Relative clause ("A is a number that yields ... upon division by 9.")
S_REL -> 'A' 'is' 'a' 'number' 'that' YIELD_V QR_PAIR 'upon' 'division' 'by' DIVISOR '.'

# 3. Gerund phrase subject ("Dividing the number A by 9 results in ...")
S_GERUND -> 'Dividing' DIVIDEND 'by' DIVISOR RESULT_V QR_PAIR '.'

# 4. Fronted past participle ("Divided by 9, the number A leaves ...")
S_PARTICIPLE -> 'Divided' 'by' DIVISOR ',' DIVIDEND LEAVE_V QR_PAIR '.'

# 5. Nominalized property clause ("A is a number with the property that its division by 9 ...")
S_PROPERTY -> 'A' 'is' 'a' 'number' 'with' 'the' 'property' 'that' 'its' 'division' 'by' DIVISOR YIELD_V QR_PAIR '.'

# Core entities
DIVIDEND -> 'A' | 'the' 'number' 'A'
DIVISOR -> '9'

# Quotient & Remainder clauses (for Pattern 1)
QR_CLAUSE -> 'the' 'quotient' 'is' '6' 'and' 'the' 'remainder' 'is' '5'
QR_CLAUSE -> 'the' 'remainder' 'is' '5' 'and' 'the' 'quotient' 'is' '6'

# Quotient & Remainder noun phrases (for Patterns 2-5)
QR_PAIR -> Q_NP CONJ R_NP | R_NP CONJ Q_NP
Q_NP -> 'a' 'quotient' 'of' '6'
R_NP -> 'a' 'remainder' 'of' '5'
CONJ -> 'and' | 'with'

# Agreement-safe verb phrases
YIELD_V -> 'yields' | 'produces' | 'gives'
RESULT_V -> 'results' 'in' | 'yields' | 'produces'
LEAVE_V -> 'leaves' | 'yields' | 'gives' """
