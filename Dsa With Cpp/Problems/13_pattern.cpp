#include<iostream>
using namespace std;
int main(){
  int i,j,n;
  cout<<"Enter a no. ";
  cin>>n;
  for(i=1;i<n+1;i++){
    for(j=1;j<i+1;j++){
      cout<<i<<" ";
    }
    cout<<endl;
  } 
  return 0;
}