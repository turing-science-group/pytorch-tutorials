import nltk
import random

grammar = nltk.CFG.fromstring("""
    S -> DirectQ '?' | PoliteQ '?' | SubsetQ '?'
    DirectQ -> 'how' 'many' PrimeNP ExistVerb RangeExpr InclusiveTag
    PoliteQ -> PoliteHowMany 'how' 'many' PrimeNP ExistVerb RangeExpr InclusiveTag
    PoliteQ -> PoliteCount CountVerb 'the' 'number' 'of' PrimeNP RelClause InclusiveTag
    SubsetQ -> 'out' 'of' 'all' 'the' DomainNP RangeExpr ',' 'how' 'many' 'of' 'them' 'are' PrimeAdj
    SubsetQ -> 'how' 'many' 'of' 'the' DomainNP RangeExpr 'are' PrimeAdj
    PoliteHowMany -> 'can' 'you' 'tell' 'me' | 'could' 'you' 'tell' 'me' | 
    PoliteCount   -> 'can' 'you' | 'could' 'you' | 'please'
    CountVerb     -> 'count' | 'find' | 'determine'
    PrimeNP       -> 'prime' 'numbers' | 'primes'
    PrimeAdj      -> 'prime'
    DomainNP      -> 'numbers' | 'integers'
    ExistVerb     -> 'exist' | 'fall' | 'lie' | 'are'
    RelClause     -> RelPron 'are' 'larger' 'than' 'X' 'and' 'smaller' 'than' 'Y'
    RelClause     -> RelPron ExistVerb RangeExpr
    RelPron       -> 'which' | 'that'
    RangeExpr     -> 'from' 'X' 'to' 'Y'
    RangeExpr     -> 'between' 'X' 'and' 'Y'
    RangeExpr     -> 'in' 'the' 'interval' 'from' 'X' 'to' 'Y'
    InclusiveTag  -> ',' 'inclusive' | """)

def generate_random_sentence(cfg, symbol):
    if isinstance(symbol, str):
        return [symbol]
    productions = cfg.productions(lhs=symbol)
    chosen_production = random.choice(productions)
    words = []
    for sym in chosen_production.rhs():
        words.extend(generate_random_sentence(cfg, sym))
    return words

# Generate and print 20 random sentences
for _ in range(20):
    sentence_words = generate_random_sentence(grammar, grammar.start())
    print(" ".join(sentence_words))
