#include<iostream>
using namespace std;
int main(){
  int i,n;
  int sum = 0;
  cout<<"Enter value of n: ";
  cin>>n;
  for(i=1;i<=n;i++){
    if(i%2!=0){
      sum = sum + i;
    }
  }
  cout<<"Addition Of Odd Numbers: "<<sum;
  return 0;
}