"""
Main entry point for the Digital Auscultation Experiment.

This script coordinates the execution of the experiment by:
- Assigning participants to groups and trial sequences
- Running a probe phase
- Iterating through all trials in the participant's sequence
- Displaying stimuli, recording responses, and collecting scale ratings
- Saving results after each trial
- Restoring interrupted sessions from saved data

The display logic for individual screens is handled by `src.gui.experiment.Experiment`.

Data sources:
- `trials.csv`: List of available trials with metadata (stimulus filenames, labels, etc.)
- `matrix.csv`: Pre-generated trial order for each participant key
- `out/`: Folder containing saved participant result files

Execution modes:
- **Normal**: Starts a new experiment session
- **Restore**: Continues an interrupted session from the last completed trial
"""

import random

import pandas as pd
import pygame

import util.utils as Tools
from gui.experiment import Experiment
from util.constants import PATH

global_path = PATH + "out/"
csv_stimuli_path = PATH + "stimuli/csv/"
path_trials = csv_stimuli_path + "trials.csv"
trials = pd.read_csv(path_trials, sep=";")
seqs = pd.read_csv(csv_stimuli_path + "matrix.csv", sep=",", index_col=0)


def gen_matrix(n: int, m: int, rangex: range, name: str) -> None:
    """
    Generate and save a participant–trial assignment matrix.

    Each row corresponds to a participant and contains a random permutation
    of trial indices.

    Parameters
    ----------
    n : int
        Number of participants (rows in the matrix).
    m : int
        Number of trials per participant (columns in the matrix).
    rangex : iterable
        The range or list of trial indices to sample from.
    name : str
        Output CSV filename (path included if not in current directory).

    Returns
    -------
    None
        Saves the generated matrix as a CSV file.
    """
    matrix = pd.DataFrame(columns=range(0, m))
    for i in range(n):
        randomlist = random.sample(rangex, m)
        matrix.loc[len(matrix)] = randomlist
    matrix.to_csv(name)


def loop(trials_iter: pd.Series, group: str) -> None:
    """
    Iterate over all trials in the participant's sequence.

    After each trial, results are appended to `exp.data` and saved to CSV.
    A break screen is shown after the 20th trial.

    Parameters
    ----------
    trials_iter : pd.Series
        Ordered list of trial indices for this participant.
    group : str
        Participant group label.

    Returns
    -------
    None
    """
    if len(trials_iter) == 0:
        return
    for i in range(trials_iter.shape[0]):
        if i == 20:
            exp.exp_break20()
        index = trials_iter[i]
        trial = trials.iloc[index, :]
        row = do_trial(group, i, trial)
        print(row)
        exp.data.loc[len(exp.data)] = row
        exp.data.to_csv(global_path + name + ".csv", index=False)


def do_trial(group: str, i: int, trial: pd.Series) -> list:
    """
    Run the full screen sequence for a single trial.

    The sequence of screens shown depends on the participant's group.

    Parameters
    ----------
    group : str
        Participant group label (e.g., "A" or "B").
    i : int
        Trial number within the current session (0-indexed).
    trial : pd.Series
        Trial data row from `trials.csv`.

    Returns
    -------
    list
        Collected trial results, including:
        [trial_id, repeat_count_pre, class_pre, rt_pre, conf_pre,
         repeat_count_post, class_post, rt_post, conf_post,
         usefulness, trust]
    """
    exp.vignette(trial)

    if group == "B":
        repeat = exp.show_video(trial)
        res, react_time = exp.classify()
        conf = exp.measure_confidence()
        row = [trial[0], repeat, res, react_time, conf]
    else:
        row = [trial[0], -1, -1, -1, -1]

    exp.display_info(trial)

    if group == "B":
        repeat2 = exp.show_video(trial, repeat_after=False)
    else:
        repeat2 = exp.show_video(trial)

    res2, react_time2 = exp.classify()
    conf2 = exp.measure_confidence()
    use = exp.measure_usefullness()

    if ((i + 1) % 5) == 0:
        trust = exp.measure_trust()
    else:
        trust = -1

    row += [repeat2, res2, react_time2, conf2, use, trust]
    return row


def test(group: str) -> None:
    """
    Run the probe (practice) phase before the main experiment.

    Uses the last trial in `trials.csv` for demonstration. Repeats until the
    participant chooses to start the experiment.

    Parameters
    ----------
    group : str
        Participant group label.

    Returns
    -------
    None
    """
    test = True
    trial = trials.iloc[-1, :]
    while test:
        do_trial(group, 0, trial)
        exp.measure_trust()
        repeat = exp.probe_end()
        if repeat == 1:
            test = False


def restore_session():
    """
    Restore an interrupted experiment session.

    Prompts the experimenter for the saved data file name and participant key,
    then resumes from the trial following the last completed one.

    Returns
    -------
    tuple
        (key, group, exp, trials_iter)
        key : int
            Participant key (row index in `matrix.csv`).
        group : str
            Participant group label.
        exp : Experiment
            Experiment instance with restored state.
        trials_iter : pd.Series
            Remaining trial indices to run.
    """
    file = input("Enter the file name (see directory files): ")
    data = pd.read_csv(global_path + file)
    key = int(input("Enter the key: "))
    stop_index = trials.index[trials["File Nummer"] == data.iloc[-1, 0]].tolist()[0]
    group = file[:1]
    display = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    clock = pygame.time.Clock()
    trials_iter = seqs.iloc[key, :]
    exp = Experiment(display, clock, trials, pd.read_csv(global_path + file), group)
    index = int(trials_iter[trials_iter == stop_index].index.tolist()[0]) + 1
    trials_iter = trials_iter[index:]
    return key, group, exp, trials_iter


if __name__ == "__main__":
    pygame.init()
    restore = False  # Switch to True to resume from a saved session

    if restore:
        key, group, exp, trials_iter = restore_session()
    else:
        display = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        clock = pygame.time.Clock()
        key = int(Tools.get_key(display, clock))
        trials_iter = seqs.iloc[key, :]
        group = Tools.set_group(key)
        exp = Experiment(display, clock, trials, Tools.generate_trial_dataset(), group)
        exp.welcome()
        exp.instruct()
        exp.instruct2()
        exp.group_instruct(group)
        test(group)
        exp.exp_start()

    name = Tools.set_filename(exp.group, key)
    loop(trials_iter, group)
    exp.screen_wait()
    pygame.quit()
    quit()
