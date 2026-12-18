#include<iostream>
using namespace std;
int main(){
  int i,j,n,nn;
  nn = 1;
  cout<<"Enter a no.: ";
  cin>>n;
  for(i=0;i<n;i++){
    for(j=0;j<i+1;j++){
      cout<<nn<<" ";
      nn++;
    }
    cout<<endl;
  }
  return 0;
}