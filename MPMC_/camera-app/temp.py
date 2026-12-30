# import face_recognition

# print("It works!")

            # camera = cv2.VideoCapture(0)
            # ret, frame = camera.read()
            # small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
            # rgb_frame = small_frame[:, :, ::-1]

            # face_locations = face_recognition.face_locations(rgb_frame)
            # face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

            # for face_encoding in face_encodings:
            #     matches = face_recognition.compare_faces(known_encodings, face_encoding)
            #     if True in matches:
            #         matched_index = matches.index(True)
            #         name = known_names[matched_index]
            #         print(f"Face recognized: {name}")
            #         break
            # _, jpeg = cv2.imencode('.jpg', frame)