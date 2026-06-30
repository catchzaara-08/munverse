function JudgePanel({ verdict }) {

    return (

        <div className="judge-panel">

            <h2>⚖ Judge Evaluation</h2>

            <div className="judge-content">

                {verdict}

            </div>

        </div>

    );

}

export default JudgePanel;