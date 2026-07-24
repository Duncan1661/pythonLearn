const WORK_MIN = 25;
const SHORT_BREAK_MIN = 5;


let minutes = WORK_MIN;
let seconds = 0;


let running = false;

let workSession = true;


let timer;



function updateDisplay(){

    document.getElementById("minutes").innerHTML =
        String(minutes).padStart(2,"0");


    document.getElementById("seconds").innerHTML =
        String(seconds).padStart(2,"0");

}



function countdown(){


    if(!running)
        return;



    if(seconds === 0){


        if(minutes === 0){


            if(workSession){


                workSession=false;

                minutes=SHORT_BREAK_MIN;


                document.getElementById("title").innerHTML="Break";


            }

            else{


                workSession=true;

                minutes=WORK_MIN;


                document.getElementById("title").innerHTML="Work";

            }


        }


        else{


            minutes--;

            seconds=59;

        }


    }


    else{


        seconds--;

    }


    updateDisplay();


}




function startTimer(){


    let button =
    document.getElementById("start");


    if(running){


        running=false;

        button.innerHTML="Resume";

        clearInterval(timer);


    }


    else{


        running=true;

        button.innerHTML="Pause";


        timer=setInterval(
            countdown,
            1000
        );

    }


}





function resetTimer(){


    clearInterval(timer);


    running=false;


    minutes=WORK_MIN;

    seconds=0;


    workSession=true;


    document.getElementById("title").innerHTML="Work";


    document.getElementById("start").innerHTML="Start";


    updateDisplay();


}