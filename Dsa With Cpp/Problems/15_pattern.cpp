#include<iostream>
using namespace std;
int main(){
  int i,j,n;
  cout<<"Enter a no. ";
  cin>>n;
  for(i=0;i<n;i++){
    for(j=i+1;j>=1;j--){
      cout<<j<<" ";
    }
    cout<<endl;
  } 
  return 0;
}