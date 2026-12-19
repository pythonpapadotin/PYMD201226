# Arguments: Inputs to the function
# arguemnts are x, y, z
# return value is x+y+z

#
# def sum_all_money(x, y, z):
#     add = x + y + z
#     return f"${add}"
#
#
# result = sum_all_money(10, 20, 40)
#
# result2 = sum_all_money(100, 200, 400)
#
# print(result, result2)


# default arguments

def sum_all_money(x, y, currency='USD'):
    result = None
    add = x + y
    if currency == 'USD':
        result = f"${add}"
    elif currency == 'RUPEE':
        result = f"RUPEE-{add}"
    return result


result3 = sum_all_money(20, 10)

result4 = sum_all_money(200, 100)

result5 = sum_all_money(200, 100, currency='RUPEE')

print('result3', result3)
print('result4', result4)
print('result5', result5)

# *args and **kwargs

# func calling inside func
