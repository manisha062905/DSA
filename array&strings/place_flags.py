def find_peak(A):
    peaks=[]
    for i in range(1,len(A)-1):
        if A[i]>A[i-1] and A[i]>A[i+1]:
            peaks.append(i)

    return peaks

def can_place_flags(peaks, K):
    count=1
    last_pos=peaks[0]
    for i in range(len(peaks)):
        if peaks[i]> last_pos+K:
            count+=1
            last_pos=peaks[i]
        
        if count == K:
            return True
    return False

def max_flags(A):
    peaks= find_peak(A)
    print(peaks)
    if not peaks:
        return 0
    l,r=1,len(peaks)
    max_flag=0

    while l<=r:
        mid=(l+r)//2
        if can_place_flags(peaks,mid):
            max_flag=mid
            l=mid+1
        else:
            r=mid-1
    return max_flag

print(max_flags([1, 5, 3, 4, 3, 6, 2, 7, 6, 4, 5, 2]))

def max_blocks_with_peaks(A):
    N = len(A)
    peaks = find_peak(A)
    print(peaks)
    if not peaks:
        return 0  # No peaks, no valid blocks

    for K in range(len(peaks), 0, -1):  # Start from max possible blocks
        if N % K == 0:  # Check if we can divide array into K equal parts
            block_size = N // K
            print('block size',block_size)
            found_peaks = [False] * K

            for peak in peaks:
                block_index = peak // block_size
                print('block_index',block_index)
                found_peaks[block_index] = True
                print('found_peaks',found_peaks)

            if all(found_peaks):  # If every block has a peak
                return K

    return 1

A = [1, 2, 3, 4, 3, 4, 1, 2, 3, 4, 6, 2]
print(max_blocks_with_peaks(A))

