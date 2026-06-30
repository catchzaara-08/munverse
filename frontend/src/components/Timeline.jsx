function Timeline({ currentStep }) {

    const steps = [

        "Research",

        "Moderator",

        "India",

        "USA",

        "China",

        "Judge",

        "Resolution"

    ];

    return (

        <div className="timeline">

            <h2>📅 Debate Progress</h2>

            {steps.map((step, index) => (

                <div
                    key={index}
                    className={`timeline-step ${
                        index < currentStep
                            ? "completed"
                            : index === currentStep
                            ? "active"
                            : ""
                    }`}
                >

                    {index < currentStep ? "✅" : index === currentStep ? "🟢" : "⚪"}

                    {" "}

                    {step}

                </div>

            ))}

        </div>

    );

}

export default Timeline;