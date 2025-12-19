math = 45
english = 45
nepali = 48
social = 45
computer = 30
Division = 'N/A'
min_pass_score = 32

total = math + english + nepali + social + computer
print("total :", total)

percentage = round((total/500) * 100, 2)
remark = False

if (math >= min_pass_score and english >= min_pass_score and nepali >= min_pass_score and social >= min_pass_score and computer >= min_pass_score):
    remark = True
else:
    remark = False

if (remark):
    if (percentage >= 80 and percentage <= 100):
        division = 'distinction'

    elif (percentage >= 60 and percentage < 80):
        division = 'first'

    elif (percentage >= 50 and percentage < 60):
        division = 'second'

    elif (percentage >= 32 and percentage < 50):
        division = 'third' 

else:
    division = 'N/A'


print(f'total : {total}')
print(f'percentage : {percentage}')
print(f'percentage : {percentage}%')
print(f'remark : {remark}')
print(f'division: {division}')