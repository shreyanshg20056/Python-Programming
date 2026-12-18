#include<iostream>
using namespace std;
int main(){
  int i,n;
  int sum = 0;
  cout<<"Enter a no.: ";
  cin>>n;
  for(i=1;i<=n;i++){
    if(i%3==0){
      sum = sum + i;
    }
  }
  cout<<sum<<endl;
  return 0;
}