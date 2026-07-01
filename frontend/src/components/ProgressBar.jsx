function ProgressBar({ progress }) {

    return (

        <div className="progress-container">

            <div className="progress-header">

                <span>Simulation Progress</span>

                <span>{progress}%</span>

            </div>

            <div className="progress-track">

                <div
                    className="progress-fill"
                    style={{
                        width: `${progress}%`
                    }}
                />

            </div>

        </div>

    );

}

export default ProgressBar;