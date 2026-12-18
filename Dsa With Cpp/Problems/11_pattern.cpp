#include<iostream>
using namespace std;
int main(){
  int i,n,j,sum;
  sum = 1;
  cout<<"Enter a number: ";
  cin>>n;
  for(i=1;i<=n;i++){
    for(j=1;j<=n;j++){
      cout<<sum<<" ";
      sum += 1;
    }
    cout<<endl;
    
  }
  return 0;
}