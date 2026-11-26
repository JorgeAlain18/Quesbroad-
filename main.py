
import flet as ft


def main(page: ft.Page):

    # PAGE SETTINGS
    page.title = "QuestBoard"
    page.bgcolor = "#0F172A"
    page.padding = 20
    page.spacing = 10

    # QUEST LIST
    quest_list = ft.Column(spacing=10)

    # STORE ALL QUESTS
    quests = []

    # TEXT FIELD
    quest_input = ft.TextField(
        label="New Quest",
        width=300,
        border_radius=10
    )

    # ESTIMATED TIME DROPDOWN
    time_dropdown = ft.Dropdown(
        label="Estimated Time",
        width=180,
        value="30",
        options=[
            ft.DropdownOption(key="15", text="15 minutes"),
            ft.DropdownOption(key="30", text="30 minutes"),
            ft.DropdownOption(key="60", text="1 hour"),
            ft.DropdownOption(key="120", text="2 hours")
        ]
    )

    # PRIORITY DROPDOWN
    priority_dropdown = ft.Dropdown(
        label="Priority",
        width=180,
        value="medium",
        options=[
            ft.DropdownOption(key="high", text="🔴 High"),
            ft.DropdownOption(key="medium", text="🟡 Medium"),
            ft.DropdownOption(key="low", text="🟢 Low")
        ]
    )

    # PROGRESS TEXT
    progress_text = ft.Text(
        "🏆 Progress: 0/0",
        color="#FACC15",
        size=18,
        weight=ft.FontWeight.BOLD
    )

    pending_text = ft.Text(
        "Pending: 0",
        color="#CBD5E1"
    )

    completed_text = ft.Text(
        "Completed: 0",
        color="#4ADE80"
    )

    # PROGRESS BAR
    progress_bar = ft.ProgressBar(
        value=0,
        color="#22C55E",
        bgcolor="#334155",
        width=400
    )

    # SUCCESS MESSAGE
    success_message = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "🏆 Great Job!",
                    size=26,
                    color="#FACC15",
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER
                ),

                ft.Text(
                    "You have completed all your assignments! 🎉",
                    size=18,
                    color="#4ADE80",
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER
                ),

                ft.Text(
                    "All quests completed. Excellent work!",
                    color="#CBD5E1",
                    size=14,
                    text_align=ft.TextAlign.CENTER
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10
        ),
        width=500,
        padding=25,
        bgcolor="#1E293B",
        border_radius=15,
        visible=False
    )

    # UPDATE PROGRESS
    def update_progress(e=None):

        total = len(quests)

        completed = sum(
            1 for quest in quests if quest["completed"]
        )

        pending = total - completed

        # UPDATE COUNTERS
        progress_text.value = f"🏆 Progress: {completed}/{total}"

        pending_text.value = f"Pending: {pending}"

        completed_text.value = f"Completed: {completed}"

        # UPDATE PROGRESS BAR
        progress_bar.value = (
            completed / total if total > 0 else 0
        )

        # SHOW SUCCESS MESSAGE
        success_message.visible = (
            total > 0 and completed == total
        )

        page.update()

    # COMPLETE QUEST
    def complete_quest(e, quest):

        # SAVE CHECKBOX STATE
        quest["completed"] = e.control.value

        # UPDATE PROGRESS
        update_progress()

    # SORT QUESTS BY PRIORITY
    def sort_quests():

        priority_order = {
            "high": 1,
            "medium": 2,
            "low": 3
        }

        sorted_quests = sorted(
            quests,
            key=lambda quest: priority_order[quest["priority"]]
        )

        quest_list.controls.clear()

        for quest in sorted_quests:
            quest_list.controls.append(quest["card"])

    # ADD QUEST
    def add_quest(e):

        quest_name = quest_input.value.strip()

        if quest_name == "":
            quest_input.error_text = "Please enter a quest!"
            page.update()
            return

        quest_input.error_text = None

        # GET SELECTED VALUES
        estimated_time = time_dropdown.value
        priority = priority_dropdown.value

        # FORMAT TIME
        if estimated_time == "60":
            time_text = "1 hour"

        elif estimated_time == "120":
            time_text = "2 hours"

        else:
            time_text = estimated_time + " minutes"

        # PRIORITY COLORS
        priority_colors = {
            "high": "#F87171",
            "medium": "#FACC15",
            "low": "#4ADE80"
        }

        priority_names = {
            "high": "🔴 High",
            "medium": "🟡 Medium",
            "low": "🟢 Low"
        }

        # QUEST CHECKBOX
        checkbox = ft.Checkbox(
            label=quest_name,
            value=False,
            on_change=lambda e: complete_quest(e, quest)
        )

        # DELETE QUEST
        def delete_quest(e):

            quests.remove(quest)

            sort_quests()

            update_progress()

        delete_button = ft.IconButton(
            icon=ft.Icons.DELETE_OUTLINE,
            icon_color="#F87171",
            tooltip="Delete quest",
            on_click=delete_quest
        )

        # QUEST DETAILS
        quest_details = ft.Column(
            controls=[
                ft.Text(
                    f"⏱️ {time_text}",
                    color="#CBD5E1",
                    size=12
                ),

                ft.Text(
                    priority_names[priority],
                    color=priority_colors[priority],
                    size=12,
                    weight=ft.FontWeight.BOLD
                )
            ],
            spacing=3
        )

        # QUEST CARD
        quest_card = ft.Container(
            content=ft.Row(
                controls=[
                    checkbox,
                    ft.Container(expand=True),
                    quest_details,
                    delete_button
                ]
            ),
            padding=10,
            bgcolor="#1E293B",
            border_radius=10
        )

        # SAVE QUEST
        quest = {
            "name": quest_name,
            "time": estimated_time,
            "priority": priority,
            "completed": False,
            "card": quest_card
        }

        quests.append(quest)

        # SORT QUESTS
        sort_quests()

        # RESET INPUTS
        quest_input.value = ""
        time_dropdown.value = "30"
        priority_dropdown.value = "medium"

        # UPDATE PROGRESS
        update_progress()

    # ADD BUTTON
    add_button = ft.Button(
        content="➕ Add Quest",
        bgcolor="#2563EB",
        color="white",
        on_click=add_quest
    )

    # FIXED HEADER
    header = ft.Column(
        controls=[
            ft.Text(
                "🎮 QuestBoard",
                size=42,
                color="#FACC15",
                weight=ft.FontWeight.BOLD
            ),

            ft.Text(
                "Turn your tasks into exciting quests!",
                color="#CBD5E1",
                size=16
            )
        ],
        spacing=5,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )

    header_row = ft.Row(
        controls=[header],
        alignment=ft.MainAxisAlignment.CENTER
    )

    # PROGRESS CARD
    progress_card = ft.Container(
        content=ft.Column(
            controls=[
                progress_text,
                progress_bar,

                ft.Row(
                    controls=[
                        pending_text,
                        completed_text
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                )
            ],
            spacing=12
        ),
        padding=20,
        bgcolor="#1E293B",
        border_radius=15
    )

    # CENTER SUCCESS MESSAGE
    success_row = ft.Row(
        controls=[
            success_message
        ],
        alignment=ft.MainAxisAlignment.CENTER
    )

    # SCROLLABLE CONTENT
    content = ft.Column(
        controls=[
            # CREATE QUEST TITLE
            ft.Text(
                "📌 Create a New Quest",
                size=18,
                weight=ft.FontWeight.BOLD,
                color="white"
            ),

            # QUEST NAME AND ADD BUTTON
            ft.Row(
                controls=[
                    quest_input,
                    add_button
                ],
                wrap=True
            ),

            # TIME AND PRIORITY
            ft.Row(
                controls=[
                    time_dropdown,
                    priority_dropdown
                ],
                wrap=True
            ),

            # QUEST LIST TITLE
            ft.Text(
                "📜 Your Quests",
                size=20,
                weight=ft.FontWeight.BOLD,
                color="white"
            ),

            # QUESTS
            quest_list,

            ft.Divider(color="#334155"),

            # PROGRESS CARD
            progress_card,

            # CENTERED SUCCESS MESSAGE
            success_row

        ],
        spacing=15,
        scroll=ft.ScrollMode.AUTO,
        expand=True
    )

    # DISPLAY PAGE
    page.add(
        header_row,
        ft.Divider(color="#334155"),
        content
    )


# RUN APP
ft.run(main)
