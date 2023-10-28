import exprimentGUI as expG
from exprimentGUI import PATH
import pandas as pd
import Tools
import pygame
import random

global_path = PATH + "files/"
path_trials = PATH + "trials.csv"
trials = pd.read_csv(path_trials, sep=";")
seqs = pd.read_csv(PATH + "matrix.csv", sep=",", index_col=0)


# 40 trials + test, 48 probanden
# test with 24*48
def gen_matrix(n, m, rangex, name):
    """
    die Zuordnungsmatrix wird generiert
    :param n: int : # der Probanden
    :param m: int : # der Trials
    :param rangex: Wertebereich für Generation
    :param name: str : file name
    :return:
    """
    matrix = pd.DataFrame(columns=range(0, m))
    for i in range(n):
        randomlist = random.sample(rangex, m)
        matrix.loc[len(matrix)] = randomlist
    matrix.to_csv(name)


def loop(trials_iter, group):
    """
    Die Hauptschleife, in der iteriert wird.
    Die Ergebnisse werden nach jeder Iteration (nach jedem Trial) in die .csv-Datei gespeichert.
    :param trials_iter: eine Liste mit den IDs aus trials.csv
    zB [5,3] - es werden 2 mal iteriert, erst kommt 5.Fall, dann 3.
    :param group:str : Probandengruppe
    :return:
    """
    if len(trials_iter) == 0:
        return
    for i in range(trials_iter.shape[0]): # trials_iter.shape[0]-20 means gesamtanzahl an trials - 20
        if i == 20:
            exp.exp_break20()
        index = trials_iter[i]
        trial = trials.iloc[index, :]
        row = do_trial(group, i, trial)
        print(row)
        exp.data.loc[len(exp.data)] = row
        exp.data.to_csv(global_path + name + '.csv', index=False)


def do_trial(group, i, trial):
    """
    Hier wird die Screen-Reihenfolge für jede Iteration (jedes Trial) definiert
    :param group:str : Probandengruppe
    :param i: int: trial number in der Hauptschleife
    :param trial: list() - eine Zeile von trials.csv als Liste
    :return: list() - Ergebnisliste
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
    print(i)
    if ((i+1) % 5) == 0:
        trust = exp.measure_trust()
    else:
        trust = -1
    row2 = [repeat2, res2, react_time2, conf2, use, trust]
    row += row2
    return row


def test(group):
    """
    definiert die Screen-Reihenfolge des Probedurchlaufes
    :param group:str : Probandengruppe
    :return:
    """
    test = True
    trial = trials.iloc[-1, :]  # takes last sample from trial.csv
    while (test):
        do_trial(group, 0, trial)
        trust = exp.measure_trust()
        repeat = exp.probe_end()
        if repeat == 1:
            test = False


def restore_session():
    """
    beim Abbruch des Experiments wird den Ablauf des Experimentes wiederherstellt,
    das Experiment fängt wieder ab dem letzten gemachten Trial an.
    :return:
    """
    file = input("Enter the file name (see directory files): ")
    data = pd.read_csv(global_path + file)
    key = int(input("Enter the key: "))
    stop_index = trials.index[trials['File Nummer'] == data.iloc[-1, 0]].tolist()[0]
    group = file[:1]
    display = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    clock = pygame.time.Clock()
    trials_iter = seqs.iloc[key, :]
    exp = expG.Experiment(display, clock, trials, pd.read_csv(global_path + file), group)
    index = int(trials_iter[trials_iter == stop_index].index.tolist()[0]) + 1
    trials_iter = trials_iter[index:]
    return key, group, exp, trials_iter


# don't forget to add trials shuffling
if __name__ == '__main__':
    pygame.init()
    restore = False # True if you'd like to switch to restore modus
    if restore:
        key, group, exp, trials_iter = restore_session()
    if restore == False:
        display = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        clock = pygame.time.Clock()
        key = int(Tools.get_key(display, clock))
        trials_iter = seqs.iloc[key, :]
        group = Tools.set_group(key)
        exp = expG.Experiment(display, clock, trials, Tools.generate_trial_dataset(), group)
        exp.welcome()
        exp.instruct()
        exp.instruct2()
        exp.group_instruct(group)
        test(group)
        exp.exp_start()
    name = Tools.set_filename(exp.group, key)
    loop(trials_iter ,group)
    exp.screen_wait()
    pygame.quit()
    quit()

