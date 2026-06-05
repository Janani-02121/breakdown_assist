#!"C:\Users\acer\AppData\Local\Programs\Python\Python311\python.exe"
print("content-type:text/html \r\n\r\n")
import pymysql, cgi, cgitb

cgitb.enable()
store = cgi.FieldStorage()
con = pymysql.connect(host="localhost", password="", user="root", database="quickfix")
cur = con.cursor()

print("""

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>user profile</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH" crossorigin="anonymous">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js" integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz" crossorigin="anonymous"></script>
    <script src="https://unpkg.com/boxicons@2.1.4/dist/boxicons.js"></script>
        <link href='https://unpkg.com/boxicons@2.1.4/css/boxicons.min.css' rel='stylesheet'>

    <style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,100;0,200;0,300;0,400;0,500;0,600;0,700;0,800;0,900;1,100;1,200;1,300;1,400;1,500;1,600;1,700;1,800;1,900&display=swap');
    *{
        margin: 0px;
        padding: 0px;
        box-sizing: border-box;
        font-family: "Poppins", sans-serif;
        font-weight: 300;
    }
        body {
            background-color: #FFF8F0;
            color: #020202;
            display: flex;
            flex-direction: column;
            align-items: center;
            font-size: 22px;
            height: 100vh;
        }

        form {
            width: 500px;
        }

        .side-nav1 {
            font-size: 20px;
            font-weight: 500;
        }

        .custom-shadow {
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
        }

        .blur-effect {
            backdrop-filter: blur(1px); 
            background-color: rgba(255, 255, 255, 0.2); 
            padding: 20px;
            border-radius: 10px;
        }

        #sidebar {
            background: rgba(255, 255, 255, 0.1); 
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
        }

        .main-content {
            flex-grow: 1;
            padding: 20px;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2); 
            background: rgba(255, 255, 255, 0.01); 
        }

        .nav-link {
            padding: 10px 20px;
            color: #000;
            text-decoration: none;
            border-radius:10px !important;
            display: block;
            font-size: 17px; /* Make all text the same size */
            transition: all ease 0.6s;
            font-weight: 500;
        }

        .nav-link:hover {
            background-color: #083D77 !important;
            color: #ffffff !important;
            border-radius: 4px;
        }

        .nav-link:active {
            background-color: #083D77 !important;
            color: #ffffff !important;
        }

        .active {
            background-color: #083D77 !important;
            color: #ffffff;
            border-radius: 4px;
        }

        .text {
            font-size: 17px;
            color: #000000;
            padding: 5px 10px;
            transition: all ease 0.6s;
        }
        .text:hover{
            color: #083D77;
            transition: all ease 0.6s;

        }

        .accordion-item {
            margin-bottom: 20px; 
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(128, 125, 125, 0.527); 
        }

        .accordion-button {
            font-size: 17px;
            font-weight: 500;
            padding: 10px 20px;
            border-radius: 10px;
            transition: all ease 0.6s;
            background-color: #FFF8F0;

        }
        .accordion-button:hover{
            background-color: #083D77;
            color: #FFF8F0;
            transition: all ease 0.6s;

        }

        .accordion-body{
            background-color: #FFF8F0;
                    }

        .accordion-body a{
            color: #ff8800;
                    }
        .accordion-item a {
            display: block;
            padding: 10px 20px;
            font-size: 17px;
            font-weight: 500;
        }

        .main-header {
            position: relative;
            width: 100%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 20px;
            height: 100px;
        }
        
         span{
    color: rgb(49, 124, 209);
    font-weight: 400;
    margin-left: 6px;
  }

        .main-header h1 {
            margin-left: -150px;
            text-align: center;
            flex-grow: 1;
        }

        .logout-btn {
            background-color: rgb(244, 67, 54);
            color: #fff;
            border: none;
            padding: 10px 20px;
            border-radius: 10px;
            font-size: 17px;
            box-shadow: 0 4px 6px rgba(244, 67, 54, 0.71); 
            transition: all ease 0.6s;
        }

        .logout-btn:hover {
            background-color: #d32f2f;
            box-shadow: 0 6px 8px rgba(255, 112, 101, 0.71);
        }

        .main-header img {
            max-width: 350px;
        }
        .lol{
            color: #ffffff !important;
        }
        .accordion-button{
            box-shadow: none !important;
        }

    </style>
</head>

<body>
    <div class="main-header">
        <a href="#"><img src="./assets/logo.png" width="350px"></a>
        <h1>User Details</h1>
        <a class="logout-btn text-decoration-none" href="./adminLogin.py" >Logout</a>
    </div>

    <div class="container-fluid mt-3 flex-grow-1 d-flex">
        <div class="col-md-3 col-lg-2 d-flex flex-column rounded-2 p-3" id="sidebar">
            <div class="accordion" id="accordionExample">
                <div class="accordion-item">   
                    <a class="nav-link " style="background-color: #FFF8F0;" href="./adminDashboard.py">
                       Dashboard
                    </a>
                </div>
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapseTwo" aria-expanded="false" aria-controls="collapseTwo">
                            Registration requests
                        </button>
                    </h2>
                    <div id="collapseTwo" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./adminMechRequests.py" class="text-decoration-none text">Mechanic Requests</a>
                        </div>
                    </div>
                </div>
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapseThree" aria-expanded="false" aria-controls="collapseThree">
                            Current Problems
                        </button>
                    </h2>
                    <div id="collapseThree" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./adminpending.py" class="text-decoration-none text">Pending Requests</a>
                            <a href="./adminactive.py" class="text-decoration-none text">Active Requests</a>
                        </div>
                    </div>
                </div>

                 <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFour" aria-expanded="false" aria-controls="collapseFour">
                            Completed Problems
                        </button>
                    </h2>
                    <div id="collapseFour" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./admincompleted.py" class="text-decoration-none text">Completed Requests</a>
                            <a href="./admincancelled.py" class="text-decoration-none text">Cancelled Requests</a>
                        </div>
                    </div>
                </div>
                <div class="accordion-item ">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed "  type="button" data-bs-toggle="collapse" data-bs-target="#collapseFive" aria-expanded="false" aria-controls="collapseFive">
                          Revenue
                        </button>
                    </h2>
                    <div id="collapseFive" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./priceUpdate.py" class="text-decoration-none text">Price Settings</a>
                            <a href="./adminRevenue.py"  class="text-decoration-none text">Admin revenue</a>
                        </div>
                    </div>
                </div>
                 <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed active" style="color: #FFF8F0;" type="button" data-bs-toggle="collapse" data-bs-target="#collapsesix" aria-expanded="false" aria-controls="collapsesix">
                        Profile
                        </button>
                    </h2>
                    <div id="collapsesix" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./userProfile.py"  style="color: #083D77;" class="text-decoration-none text">User Profile</a>
                            <a href="./mechanicProfile.py" class="text-decoration-none text">Mechanic Profile</a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
          <div class="col-md-9 col-lg-10 main-content ms-1 rounded-2">""")
query = """SELECT * FROM userreg"""
cur.execute(query)
q = cur.fetchall()

# Table header
print("""
<table class="table table-dark table-hover table-bordered">
    <thead>
        <tr class="table-secondary">
            <th scope="col">S.No</th>
            <th scope="col">Username</th>
            <th scope="col">Profile</th>
            <th scope="col">Phone</th>
            <th scope="col">E-mail</th>
            <th scope="col">Action</th>
        </tr>
    </thead>
    <tbody class="table-group-divider">
""")
sno=1
for i in q:
    print(f"""
        <tr>
       <th scope="row">{sno}</th>
            <td>{i[1]}</td>
            <td><img src="./assets/{i[19]}" width="80px"></td> 
            <td>{i[5]}</td>                     
             <td>{i[6]}</td> 
             <td><button type="button" class="btn btn-warning" data-bs-toggle="modal" data-bs-target="#exampleModal{i[0]}">
  View details
</button></td> 
            
        </tr>
    """)
    sno+=1

    print(f"""
    
<div class="modal fade" id="exampleModal{i[0]}" tabindex="-1" aria-labelledby="exampleModalLabel" aria-hidden="true">
  <div class="modal-dialog">
    <div class="modal-content">
      <div class="modal-header">
        <h1 class="modal-title fs-5" id="exampleModalLabel">Modal title</h1>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <div class=" d-flex p-5 ">
      <div > <h5>Name: <span>{i[1]} {i[2]}</span></h5> <h5>DOB: <span>{i[3]}</span></h5> <h5>Gender: <span>{i[4]}</span></h5> <h5>Email: <span>{i[6]}</span></h5> <h5>Phone: <span>{i[5]}</span></h5>
             <h5>Address1: <span>{i[7]}</span></h5> <h5>Address2: <span>{i[8]}</span></h5> <h5>City: <span>{i[9]}</span></h5> <h5>Zipcode: <span>{i[10]}</span></h5> <h5>State: <span>{i[11]}</span></h5>
              <h5>Country: <span>{i[12]}</span></h5> <h5>Vehicle type: <span>{i[13]}</span></h5><h5>Vehicle model: <span>{i[14]}</span></h5><h5>Regitered number: <span>{i[15]}</span> <h5>License: <span><img src="./assets/{i[16]}" width="80px"></span></h5> 
              </h5><h5>USERNAME: <span>{i[17]}</span></h5> <h5>PASSWORD: <span>{i[18]}</span></h5> <h5>profile picture: <span><img src="./assets/{i[19]}" width="80px"></span></h5> 
             </div>         
   
        
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
        <a href="./userEditDetails.py?id={i[0]}" type="button" class="btn btn-primary">Edit</a>
      </div>
    </div>
  </div>
</div>
    """)

# Close the table and divs after loop ends
print("""
    </tbody>
</table>
        </div>
    </div>
</body>
</html>
""")
