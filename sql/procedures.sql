-- PostgreSQL stored procedures/functions (optional)

CREATE OR REPLACE FUNCTION add_student_with_course(
    p_username VARCHAR,
    p_password_hash TEXT,
    p_full_name VARCHAR,
    p_email VARCHAR,
    p_phone VARCHAR,
    p_course_id UUID
)
RETURNS VOID AS $$
DECLARE
    v_user_id UUID;
BEGIN
    IF NOT EXISTS (SELECT 1 FROM courses WHERE course_id = p_course_id) THEN
        RAISE EXCEPTION 'Course does not exist';
    END IF;

    INSERT INTO users (username, password_hash, role)
    VALUES (p_username, p_password_hash, 'STUDENT')
    RETURNING user_id INTO v_user_id;

    INSERT INTO students (user_id, full_name, email, phone, course_id)
    VALUES (v_user_id, p_full_name, p_email, p_phone, p_course_id);
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE FUNCTION update_student_course(
    p_student_id UUID,
    p_full_name VARCHAR,
    p_email VARCHAR,
    p_phone VARCHAR,
    p_course_id UUID
)
RETURNS VOID AS $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM courses WHERE course_id = p_course_id) THEN
        RAISE EXCEPTION 'Course does not exist';
    END IF;

    UPDATE students
    SET full_name = p_full_name,
        email = p_email,
        phone = p_phone,
        course_id = p_course_id,
        updated_at = CURRENT_TIMESTAMP
    WHERE student_id = p_student_id;
END;
$$ LANGUAGE plpgsql;
