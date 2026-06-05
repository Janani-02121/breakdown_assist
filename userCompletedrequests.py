#!"C:\Users\acer\AppData\Local\Programs\Python\Python311\python.exe"
print("content-type:text/html \r\n\r\n")
import pymysql, cgi, cgitb, smtplib

cgitb.enable()
store = cgi.FieldStorage()
con = pymysql.connect(host="localhost", password="", user="root", database="quickfix")
cur = con.cursor()
userid = store.getvalue("id")

print("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>user completed requests</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH" crossorigin="anonymous">
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js" integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz" crossorigin="anonymous"></script>
    <script src="https://unpkg.com/boxicons@2.1.4/dist/boxicons.js"></script>
            <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.6.0/css/all.min.css" integrity="sha512-Kc323vGBEqzTmouAECnVceyQqyqdsSiqLQISBL29aUW4U/M7pSPA/gEUZQqv1cwx4OnYxTxve5UMg5GT6L4JJg==" crossorigin="anonymous" referrerpolicy="no-referrer" />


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
            display: block;
            font-size: 17px; /* Make all text the same size */
            transition: all ease 0.6s;
            font-weight: 500;
            background-color: #FFF8F0;
            border-radius: 10px;

        }

        .nav-link:hover {
            background-color: #083D77;
            color: #ffffff !important;
            border-radius: 10px;
        }

        .nav-link:active {
            background-color: #083D77 !important;
            color: #ffffff !important;
        }

        .active {
            background-color: #083D77 !important;
            color: #ffffff;
            border-radius: 10px;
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
        .helo:hover{
            background-color: #6C5F4B !important;
            color: #FFF8F0;
            transition: all ease 0.6s;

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
        .form-control{
        width:200px !important;
        }
.form-control:focus {
        outline: none; 
        border-color: #28a745; 
        box-shadow: 0 0 5px rgba(18, 18, 18, 0.9);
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
    .control2{
            width:350px !important;
    }
    .control2:focus {
        outline: none; 
        box-shadow: 0 0 5px rgba(18, 18, 18, 0.9);
    }
    .form-select:focus {
        outline: none; 
        border-color: #14000A !important; 
        box-shadow: 0 0 5px rgba(18, 18, 18, 0.9);

    }
     table.super-table {
         border-collapse: collapse !important;
        margin: 0 auto; /* Centers the table */
        width: 80%; /* Adjust table width */

    }
    .mech:hover {
            background-color: #020202;
            box-shadow: 0 6px 8px rgba(54, 54, 54, 0.71);
        }
    }
     .text2{
              color: #083D77 !important;
            transition: all ease 0.6s;
            }  

    .super-table th, .super-table td {
        border: 1px solid #020202 !important; 
        text-align: center; /* Centers text in cells */
    }

    .super-table th {
        background-color: #f5c6cb; /* Adds background color for header */
    }

    .btn-custom {
        width: auto; /* Adjusts width according to content */
        background-color: #28a745; /* Button color */
        color: white; /* Text color */
    }
    #impo{
color:#083D77 !important;
}

      .star-rating {
            direction: rtl; /* This flips the order of elements */
            display: inline-flex;
            font-size: 30px;
            cursor: pointer;
            position: relative;
            overflow: hidden;
        }
        .star-rating input {
            display: none;
        }
        .star-rating label {
            color: #ccc;
            padding: 0 5px;
            transition: color 0.2s;
        }
        .star-rating input:checked ~ label,
        .star-rating input:checked ~ label ~ label {
            color: #f39c12;
        }
        .star-rating label:hover,
        .star-rating label:hover ~ label {
            color: #f39c12;
        }
        .feedback-form {
    background-color: rgba(255, 255, 255, 0.2); /* Semi-transparent background */
    padding: 20px;
    border-radius: 10px;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.5);
    backdrop-filter: blur(10px); /* Adds the frosted glass effect */
    -webkit-backdrop-filter: blur(10px); /* For Safari */
    max-width: 400px;
    width: 100%;
    text-align: center;
    border: 1px solid rgba(255, 255, 255, 0.3); /* Optional: adds a border with some transparency */
}  

        .feedback-form textarea {
            width: 100%;
            height: 100px;
            background-color: rgba(255, 255, 255, 0.3);
            padding: 10px;
            border-radius: 5px;
            border: 1px solid #ddd;
            margin-bottom: 20px;
           box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
            resize: none;
        }
        .feedback-form .btn1 {
            width: 100%;
            padding: 10px;
            border: none;
            border-radius: 5px;
            background-color: #3498db;
            color: #ffffff;
            font-size: 16px;
            cursor: pointer;
            transition: all ease 0.6s;
        }    
        .feedback-form .btn1:hover {    
            background-color: #064384f1 !important;
         transition: all ease 0.6s;

    </style>
</head>""")

print(f"""
<body>
    <div class="main-header">
        <a href="#"><img src="./assets/logo.png" width="350px"></a>
        <h1>Completed Requests</h1>
        <a class="logout-btn text-decoration-none" href="./userLogin.py" >Logout</a>
    </div>

    <div class="container-fluid mt-3 flex-grow-1 d-flex">
        <div class="col-md-3 col-lg-2 d-flex flex-column rounded-2 p-3" id="sidebar">
            <div class="accordion" id="accordionExample">
                <div class="accordion-item">   
                    <a class="nav-link " href="./userDashboard.py?id={userid}">
                       Home
                    </a>
                </div>
                <div class="accordion-item ">
                     <a class="nav-link " href="./help.py?id={userid}">
                       Help ?
                    </a>
                </div>
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed " type="button" data-bs-toggle="collapse" data-bs-target="#collapseThree" aria-expanded="false" aria-controls="collapseThree">
                            Current Requests
                        </button>
                    </h2>
                    <div id="collapseThree" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./userPendingrequests.py?id={userid}" class="text-decoration-none text">Pending Requests</a>
                            <a href="./userActiverequests.py?id={userid}" class="text-decoration-none  text" >Active Requests</a>
                        </div>
                    </div>
                </div>
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed active" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFour" aria-expanded="false" aria-controls="collapseFour">
                        Completed Requests
                        </button>
                    </h2>
                    <div id="collapseFour" class="accordion-collapse collapse" data-bs-parent="#accordionExample">
                        <div class="accordion-body">
                            <a href="./userCompletedrequests.py?id={userid}" class="text-decoration-none text" id="impo">Completed requests</a>
                            <a href="./userCancelledrequests.py?id={userid}" class="text-decoration-none text">Cancelled requests</a>
                        </div>
                    </div>
                </div>
            </div>
        </div>""")


mech = f"""select * from problem where userstatus='' and mechstatus='accepted' and finalstatus='solved' and userid='{userid}' """
cur.execute(mech)
mechdetails = cur.fetchall()

if mechdetails:
        problemid = mechdetails[0][0]
        mechid = mechdetails[0][2]
        problem = mechdetails[0][4]
        area = mechdetails[0][6]
        mechname = mechdetails[0][8]
        status = mechdetails[0][3]
        mechstatus = mechdetails[0][9]
        price = mechdetails[0][11]
        time = mechdetails[0][19]

        userdetails = f"""select firstname from userreg where id='{userid}' """
        cur.execute(userdetails)
        username = cur.fetchone()

        userdetails = f"""select mail from userreg where id='{userid}' """
        cur.execute(userdetails)
        usermail = cur.fetchone()
        print(f"""
        <div class="col-md-9 col-lg-10 main-content ms-1 rounded-2">
            <table style="font-size:17px;"  class="table table-striped table-dark table-bordered table-hover">
        <thead>
            <tr class="table-secondary">
                <th scope="col">S.No</th>
                <th scope="col">Mechanic name</th>
                <th scope="col">Problem</th>
                <th scope="col">Vehicle model</th>
                <th scope="col">Stucked city</th>
                <th scope="col">Date</th>               
                <th scope="col">Stars</th>
                </tr>
        </thead>
        <tbody>""")
        mech = f"""select * from problem where userstatus='' and mechstatus='accepted' and finalstatus='solved' and userid='{userid}' """
        cur.execute(mech)
        mechdetails = cur.fetchall()
        sno=1
        for i in mechdetails:
            problem = i[4]
            problemid = i[0]
            area = i[6]
            vehiclemodel = i[26]
            mechname = i[8]
            status = i[3]
            stars = i[16]
            date=i[19]
            sliced=date[0:10]
            star_html = '<span>'
            try:
                stars = int(stars)
            except (ValueError, TypeError):
                stars = 0
            for _ in range(int(stars)):
                star_html += '<i class="fa-solid fa-star text-warning"></i> '
            star_html += '</span>'
            print(f"""       
                <tr>
                    <td scope="row">{sno}</td>
                    <td>{mechname}</td>
                    <td>{problem}</td>
                    <td>{vehiclemodel}</td>
                    <td>{area}</td>
                    <td>{sliced}</td>
                      <td>          """)
            if i[16]=='':
                print(f""" <button type="button" class="btn btn-primary" data-bs-toggle="modal" data-bs-target="#exampleModal">
          Give feedback
        </button>
    
    <div class="modal fade" id="exampleModal" tabindex="-1" aria-labelledby="exampleModalLabel" aria-hidden="true">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h1 class="modal-title text-dark mt-3 fs-5" id="exampleModalLabel">Please give your valuable feedback for {mechname}!</h1>
            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
          </div>
          <div class="modal-body">
            <form action="" method="post" class="d-flex justify-content-center" >
                <div class="feedback-form mt-5 mx-5">
                   
                    <textarea name="comments" class="" placeholder="Write your feedback here..." required></textarea>
                    <div class="star-rating mb-4">
                        <input type="radio" name="rating" id="star5" value="5"><label for="star5"><i class="fa-solid fa-star"></i></label>
                        <input type="radio" name="rating" id="star4" value="4"><label for="star4"><i class="fa-solid fa-star"></i></label>
                        <input type="radio" name="rating" id="star3" value="3"><label for="star3"><i class="fa-solid fa-star"></i></label>
                        <input type="radio" name="rating" id="star2" value="2"><label for="star2"><i class="fa-solid fa-star"></i></label>
                        <input type="radio" name="rating" id="star1" value="1"><label for="star1"><i class="fa-solid fa-star"></i></label>
                    </div>
                    <input type="hidden" value="{problemid}" name="pid">
                    <input type="submit" class="btn1 feed" name="submit" value="Submit Feedback" >
        
                </div>
            </form>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-danger" data-bs-dismiss="modal">Close</button>
           
          </div>
        </div>
      </div>
    </div>""")
            else:
                print(f"""{star_html}</td>
           </tr>""")
                sno+=1
        print("""
        </tbody>
    </table>
    </div>
    </div>
    </body>
</html>
    """)

submit=store.getvalue("submit")


if submit!= None:
    comments = store.getvalue("comments")
    ratings = store.getvalue("rating")
    problemid = store.getvalue("pid")
    update=f"""update problem set stars='{ratings}', comments='{comments}' where id='{problemid}'"""
    cur.execute(update)
    con.commit()
    print(f"""<script>location.href="userCompletedrequests.py?id={userid}"
                                            alert("Thanks for your valuable feedback!")
                                  </script>""")




