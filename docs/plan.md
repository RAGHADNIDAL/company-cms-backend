**Project Plan**
 1. **Pages**
-- Public pages--
- Home `/` : main heading, short introduction, and featured services. All text comes from the database.
- About `/about` : text about the company, loaded from the database.
- Services `/services` : a list of services with descriptions, loaded from the database.
- Contact `/contact` : a form with name, email, and message fields. When sent, the message is saved in the database and the admin can read it in the dashboard.
- Sign up `/signup` : a form with name, email, and password fields. When the button is clicked, a new user account is created in the database with the User role, and the password is saved as a hash (not plain text). The admin can see the new account in the dashboard.
- Login `/login` : a form with email and password fields. When the button is clicked, the server finds the account by email and checks the password against the saved hash. If correct, the user is logged in: a User goes to the profile page, and an Admin goes to the dashboard. If wrong, or if the account is deactivated, an error message is shown.

--User pages--
- Profile `/profile` : only for logged-in users. Each user sees their own name, email, and short biography. They can edit their name and biography and save the changes. The email is shown but cannot be edited.
- Change password `/profile/password` : only for logged-in users. A form with current password, new password, and confirm new password. The server checks that the current password is correct and that the new password and confirmation match, then saves the new password as a hash. (Forgot password by email later.)

-- Admin pages--
- Overview `/admin` : only for admins. The first page the admin sees after login. Shows the total number of users, services, and contact messages, counted from the database tables.
- Website content `/admin/content` : only for admins. A form with 3 fields: home heading, home introduction, and About text. The admin edits the text and saves it, and the changes appear on the Home and About pages right away.
- Services `/admin/services` : only for admins. Shows all services in a table. The admin can add a new service (title and description), edit a service, delete a service, and choose if a service is featured. Changes appear on the Services page, and featured services appear on the Home page.
- Users `/admin/users` : only for admins. Shows all user accounts in a table (name, email, role, and status). The admin can activate or deactivate an account. A deactivated user cannot log in or use protected features. Accounts are not deleted, so a deactivated account can be activated again.
- Contact messages `/admin/messages` : only for admins. Shows all contact messages name, email, message, and date. The admin can read and delete messages.

2. **Database tables**

**users:**
- id (int) : unique number for each user
- name (string) : the user's name, from the Sign up form
- email (string, unique) : used to log in
- password_hash (string) : the password saved as a hash
- bio (text) : short biography, edited in the Profile page
- role (string) : "user" or "admin"
- is_active (boolean) : false if the admin deactivated the account
- created_at (datetime) : when the account was created

**website_content:**
   --This table has only one row edited by the admin--
- id (int)
- home_heading (string) : main heading on the Home page
- home_intro (text) : short introduction on the Home page
- about_text (text) : text on the About page

**services:**
- id (int)
- title (string) : service name
- description (text) : service description
- is_featured (boolean) : true if the service is shown on the Home page

**contact_messages:**
- id (int)
- name (string) : sender's name
- email (string) : sender's email
- message (text) : the message
- created_at (datetime) : when the message was sent

3.  **Roles**

| Action                           | Visitor | User | Admin |
|                                  |         |      |       |
| Browse public pages              | Yes     | Yes  | Yes   |
| Send a contact message           | Yes     | Yes  | Yes   |
| Sign up and log in               | Yes     | -    | -     |
| View and edit own profile        | No      | Yes  | Yes   |
| Change own password              | No      | Yes  | Yes   |
| Edit website content             | No      | No   | Yes   |
| Add, edit, delete services       | No      | No   | Yes   |
| Activate or deactivate users     | No      | No   | Yes   |
| Read and delete contact messages | No      | No   | Yes   |



