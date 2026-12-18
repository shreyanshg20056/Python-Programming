#include<iostream>
using namespace std;
int main(){
  int i,j,n,k;
  int nn = 1;
  cout<<"Enter a no.: ";
  cin>>n;
  for(i=n;i>0;i--){
    for(j=0;j<i;j++){
      cout<<" ";
      for(k=i+1;k>1;k--){
      cout<<nn<<" ";
    }
    
  }
  cout<<endl;
  nn++;
  }
  return 0;
}