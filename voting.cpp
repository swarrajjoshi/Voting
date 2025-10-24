#include <iostream>
#include <string>

#define clrscr(); system("cls");
using namespace std;

int main() {
    int voterIDs[] = {1,1032241092, 1032241093, 1032241094, 1032241095, 1032241096,
                      1032241097, 1032241098, 1032241099, 1032241100, 1032241101,
                      1032241102, 1032241103, 1032241104, 1032241105, 1032241106,
                      1032241107, 1032241108, 1032241109, 1032241110, 1032241111};
    string passwords[] = {"A","UJ", "DJ", "SJ", "MK", "JK", "AK", "PK", "RK", "PK", "SK",
                          "AK", "AK", "IK", "SK", "AK", "SK", "YK", "DK", "HK", "DK"};
    string candidates[] = {"Mariyam Khan", "Aafiya Qureshi", "Vikas Nagve", "Neha Mishra", "Shrikrishna Sonawane"};
    int votes[5] = {0};
    int choice, id;
    string password;
    
    for(int i = 0; i < 70; i++) {
        cout << "HOME PAGE" << endl;
        cout << "Choose your option:" << endl;
        cout << "1. Login" << endl;
        cout << "2. Admin Login" << endl;
    
        cin >> choice;
        
        if (choice == 1) 
        {
            
            cout << "Enter your ID: ";
            
            cin >> id;
            bool found = false;
            system("cls");
            
            for (int j = 0; j < 20; j++) {
                if (id == voterIDs[j]) {
                    cout << "Welcome " << voterIDs[j] << endl;
                    cout << "Enter your password (In the format Initials@id): ";
                    cin >> password;
                    clrscr();
                    if (password == passwords[j] + "@" + to_string(voterIDs[j])) {
                        cout << "Login Successful" << endl;
                        found = true;
                    } else {
                        cout << "Invalid Password" << endl;
                        break;
                    }
                    break;
                }
            }
            
            if (found) {
                cout << "Choose your candidate:" << endl;
                for (int k = 0; k < 5; k++) {
                    cout << k + 1 << ". " << candidates[k] << endl;
                }
                int vote;
                cin >> vote;
                system("cls");
                cout << "Vote Registered" << endl; 
                if (vote >= 1 && vote <= 5) {
                    votes[vote - 1]++;



                    for (int j = 0; j < sizeof(voterIDs); j++) 
                    {
                        if (id == voterIDs[j]) 
                        {
                            voterIDs[j]=0;
                            passwords[j]="NULL";
                        } 
                    }
                } else {
                    cout << "Invalid choice!" << endl;
                }

                

            } 
            else {
                cout << "Invalid ID" << endl;
            }
        }
        else if (choice == 2) {
            cout << "Enter the admin password: ";
            cin >> password;
            bool adpass = false;
            adpass = password == "TCETAdmin";
            if (adpass ==true) 
            {
                cout << "Admin Login Successful" << endl;
                int inpout;
                cout << "Choose your option:" << endl;
                cout << "1. View Votes" << endl;
                
                cout << "2. End Voting" << endl;
                cout << "3. Exit" << endl;
                cin >> inpout;
                if (inpout == 1) 
                {
                    cout << "The votes are as follows:" << endl;
                    for (int k = 0; k < 5; k++) {
                        cout << candidates[k] << ": " << votes[k] << endl;

                    }
                    cout << "Total votes: " << votes[0] + votes[1] + votes[2] + votes[3] + votes[4] << endl;
                } 
                else if (inpout == 2) 
                {
                    cout << "Ending the voting..." << endl;
                    int winnerIndex;
                    cout << "The votes are as follows:" << endl;
                    for (int k = 0; k < 5; k++) {
                        cout << candidates[k] << ": " << votes[k] << endl;
                        if(votes[k] > votes[winnerIndex]) 
                        {
                            winnerIndex = k;
                        }
                    }
                    cout << "Total votes: " << votes[0] + votes[1] + votes[2] + votes[3] + votes[4] << endl;
                    cout << "The winner is: " << candidates[winnerIndex] << endl;
                    
                } 
                else if (inpout == 3) 
                {
                    cout << "Exiting the Admin" << endl;
                } 

                else 
                {
                    cout << "Invalid choice! Please enter 1, 2, 3, or 4." << endl;
                }
                
            } 
            else if (adpass == false) 
            {
                cout << "Invalid Password" << endl;
            
            }
        }

        
        else 
        {
            cout << "Invalid choice! Please enter 1, 2, or 3." << endl;
        }

        
    }
    
    return 0;
}
