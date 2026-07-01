function AgentStatus({ agents }) {


    return (

        <div className="agent-status">


            <h2>
                🤖 AI Chamber Agents
            </h2>



            <div className="agent-list">


            {

            agents.map((agent,index)=>(


                <div 
                key={index}
                className="agent-row"
                >



                    <div className="agent-name">


                        <span className="agent-icon">

                        {agent.icon}

                        </span>


                        <span>

                        {agent.name}

                        </span>


                    </div>





                    <span 

                    className={

                    agent.status.includes("Speaking")
                    ?
                    "agent-live"
                    :
                    "agent-wait"

                    }

                    >

                    {agent.status}


                    </span>



                </div>


            ))

            }


            </div>



        </div>

    );

}


export default AgentStatus;