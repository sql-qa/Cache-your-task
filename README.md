<h1 align="center">Cache Your Task</h1>


<h3 align="left"> Description</h3>

I created a tool that will let users manage tasks throughout the day. This tool allows users to enter tasks from the command line. Tasks are saved to a tasks.json file in the folder you run it from. Tasks are set to todo when added, and can be marked in-progress or done. 

<h3 align="left"> Requirements</h3>

Python3 and linux

<h3 align="left"> Installation</h3>

Clone the repo and go into the folder

```
git clone git@github.com:sql-qa/Cache-your-task.git
cd Cache-your-task
```

Make the script executable

```
chmod u+x task.py
```

Make a folder for scripts and add it to your PATH so the tool runs from anywhere

```
mkdir -p ~/.local/bin
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

Create a shortcut called task-cli that points to the script

```
ln -s ~/Cache-your-task/task.py ~/.local/bin/task-cli
```

Check it worked

```
which task-cli
```

<h3 align="left"> Usage</h3>

Add a task

```
task-cli add "Buy groceries"
```

Update a task

```
task-cli update 1 "Buy groceries and cook dinner"
```

Delete a task

```
task-cli delete 1
```

Mark a task in-progress

```
task-cli mark-in-progress 1
```

Mark a task done

```
task-cli mark-done 1
```

List all tasks

```
task-cli list
```

List tasks by status (todo, in-progress, or done)

```
task-cli list done
```

<h3 align="left"> Data Storage</h3>

Tasks are saved in tasks.json in the folder you run it from. If the file isn't there, it gets created when you add your first task.

Each task looks like this

```
{
   "id": 1,
   "description": "Buy groceries",
   "status": "todo",
   "createdAt": "2026-12-08T10:15:32.123456",
   "updatedAt": "2026-12-08T10:15:32.123456"
}
```

The file also keeps track of the next ID, so deleted task numbers never get reused.

<h3 align="left"> Project</h3>

