class Solution {
public:
    vector<int> singleNumber(vector<int>& nums) {
        long long a = 0;
        for(int i : nums){
            a ^= i;
        }
        int mask = a&(-a);
        int b = 0, c = 0;
        for(int i : nums){
            if((i&mask) != 0){
                b ^= i;
            }
            else{
                c ^= i;
            }
        }
        return {b,c};
    }
};