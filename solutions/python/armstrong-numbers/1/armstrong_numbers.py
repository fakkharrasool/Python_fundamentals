def is_armstrong_number(number):
    no_of_digits=len(str(number))
    amstrong_check=0
    for i in str(number):
        amstrong_check=amstrong_check+(int(i)**no_of_digits)
    if amstrong_check==number:
        return(True)
    return(False)
