

def k_most_frequent_numbers(arr,k):
    count_dict={}
    for i in arr:
        if i in count_dict:
            count_dict[i]=count_dict[i]+1
        else:
            count_dict[i]=1
    
    count_dict_value=list(count_dict.values())
    print(type(count_dict_value),count_dict_value)
    count_dict_value.sort()
    print(count_dict_value[-k:])
    res=[]
    for key,value in count_dict.items():
        if value in count_dict_value[-k:]:
            res.append(key)
    return res
nums = [2,2,2,1,1,1,1,5,5,5,5,5,3,3,6]
k = 3
print(k_most_frequent_numbers(nums,k))


