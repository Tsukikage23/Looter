class Solution {
public:
    bool lemonadeChange(vector<int>& bills) {
        int f = 0, t = 0;
        for(int i:bills){
            if(i == 5){
                f+=1;
            }
            else if(i == 10){
                t+=1;
                if(f == 0){
                    return false;
                }
                else{
                    f-=1;
                }
            }
            else{
                if(t >= 1 && f >= 1){
                    t-=1;f-=1;
                }
                else if(f>=3){
                    f-=3;
                }
                else{
                    return false;
                }
            }
        }
        return true;
    }
};