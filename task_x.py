def max_dct(*dicts):
    result = {}
    for d in dicts:
        for key, value in d.items():
            if key in result:
                if value > result[key]:
                    result[key] = value
            else:
                result[key] = value
    return result
def sum_dct(*dicts):
    result = {}
    for d in dicts:
        for key, value in d.items():
            if key in result:
                result[key] += value
            else:
                result[key] = value
    return result
