class Solution {
public:
    int findContentChildren(vector<int>& g, vector<int>& s) {
        int a = 0;
        int i = 0;
        int j = 0;
        int n = size(s);
        sort(g.begin(),g.end());
        sort(s.begin(),s.end());
        while(j < n && i < size(g)){
            if(s[j] >= g[i]){
                a+=1;i+=1;j+=1;
            }
            else{
                j+=1;
            }
        }
        return a;
    }
};