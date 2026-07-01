function Timeline({ stage }) {


    const steps = [
        {
            name: "Research",
            match: "Research"
        },

        {
            name: "Moderator",
            match: "Moderator"
        },

        {
            name: "India Delegate",
            match: "India"
        },

        {
            name: "USA Delegate",
            match: "USA"
        },

        {
            name: "China Delegate",
            match: "China"
        },

        {
            name: "Judge",
            match: "Judge"
        },

        {
            name: "Resolution",
            match: "Resolution"
        }
    ];


    const currentIndex = steps.findIndex(
        step => stage?.includes(step.match)
    );


    return (

        <div className="timeline">

            <h2>📅 Debate Progress</h2>


            {steps.map((step,index)=>(


                <div

                    key={index}

                    className={

                        `timeline-step ${
                        
                        index < currentIndex
                            ? "completed"

                            : index === currentIndex
                            ? "active"

                            : ""

                        }`

                    }

                >

                    {

                    index < currentIndex
                    ? "✅"

                    : index === currentIndex
                    ? "🟢"

                    : "⚪"

                    }


                    {" "}

                    {step.name}


                </div>


            ))}


        </div>

    );

}


export default Timeline;