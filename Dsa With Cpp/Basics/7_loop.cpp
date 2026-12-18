#include<iostream>
using namespace std;
int main(){
  int i,n;
  bool isPrime = true;
  cout<<"Enter a no.: ";
  cin>>n;
  for(i=2;i<=n-1;i++){
    if(n%i==0){
      isPrime = false;
      break;
    }
  }
  if(isPrime == true){
      cout<<"prime no"<<endl;
    }
    else{
      cout<<"non prime"<<endl;
    }
  
  return 0;
}