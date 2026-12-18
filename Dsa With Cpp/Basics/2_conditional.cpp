#include<iostream>
using namespace std;
int main(){
  int age;
  cout<<"Enter Age:"<<endl;
  cin>>age;
  if(age>18 && age<100){
    cout<<"You Are Eligible For Voting."<<endl;
  }
  else if(age>100){
    cout<<"You are in No Condition To Vote Old Man!!"<<endl;
  }
  else{
    cout<<"You are not Eligible For Vote."<<endl;
  }
  return 0;
}