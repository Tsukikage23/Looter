/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    bool identical(TreeNode* a, TreeNode* b){
        if(a == NULL || b == NULL){
            return a==b;
        }
        bool l = identical(a->left,b->left);
        bool r = identical(a->right,b->right);
        return l && r && (a->val == b->val);
    }
    bool isSameTree(TreeNode* p, TreeNode* q) {
        bool a = identical(p,q);
        return a;
    }
};