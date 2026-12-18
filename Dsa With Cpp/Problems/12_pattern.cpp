#include<iostream>
using namespace std;
int main(){
  int n,i;
  int j;
  cout<<"Enter a number: ";
  cin>>n;
  for(i=0;i<n;i++){
    for(j=0;j<i+1;j++){
      cout<<"* ";
    }
    cout<<endl;
  }
  // for(i=0;i<=n;i++){
  //   cout<<i*j<<endl;
  // }
  return 0;
}